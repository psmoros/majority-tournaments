/* First program for F(10) >= 8. A guard in the certificate line clamps each proposed weight to [0, 2] before scaling
   (NaN mapped to 0), so every integer weight lies in [0, 2^21 + 3] and no sum can overflow; the exact check does not
   depend on it.
   Exhaustive enumerator for FP*(N, theta), any block structure, with t - N extra rows (arg 9 = t) as in PROOF.md Lemma 4.4 (compile -DN=5,6,7)
   (described first for N = t = 7 items, all blocks of size 1, no extra rows).
   Instance: 7 distinct rows G_j (subsets of 7 items, |G_j| >= minw), 0/1 matrix M (row j = G_j) nonsingular over Q,
   integer caps c_j with floor(theta) < c_j <= |G_j| - 1, x = M^{-1}(c - theta 1) in (0,1)^7.
   Block structure: arg 8, sizes with non-singleton blocks first; rows take <= 1 item per block; x strictly increasing
   inside blocks; lost sets are top segments. Symmetry used: row permutations and permutations of the SINGLETON columns.
   Symmetry (two-level case): row and column permutations. Each orbit has a DOUBLY LEXICAL member (rows lex increasing read from
   column 0, columns lex non-decreasing read from row 0): the minimiser of Phi = sum a_ij 2^(13-i-j) over the orbit is one
   (an adjacent swap fixing a violation strictly lowers Phi; PROOF.md Lemma 4.5 (c)). We enumerate all doubly lexical matrices (some
   orbits more than once; harmless). Exactness: det by integer Bareiss; adj from a double inverse rounded, then verified
   exactly (M adj == det I in int64) -- abort on mismatch. x test in int64: y = adj (q c - p), 0 < y_e < q det (sign-normalised).
   Membership of each valid x in conv{L : |L cap G_j| <= c_j} is decided in C (dense simplex on the dual covering LP) and
   CERTIFIED by an exact integer check of a rounded primal law; FAILCAND (float value > 1, dual w printed) and UNRESOLVED
   instances go to the outfile for exact re-decision in Python (fractions). Row code bit N-1-j = item j.
   A Phi-filter (21 column transpositions) drops matrices that are not orbit minimisers.
   Work units = depth-2 prefixes in order; progress file gets "UNIT i ..." after each unit (resume with lo = last+1).
   Args: p q minw lo hi outfile progressfile   (theta = p/q; hi = -1 means all units) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#ifndef N
#define N 7
#endif
#define FULLM ((1<<(N-1))-1)
typedef long long ll;
static int NR, ROW[1<<N], W[1<<N], VIOL[1<<N], UNTIE[1<<N];
static int NB=0, BSZ[16], BLK[16], SMASK=0, FIRSTS=0; /* BLK[j] = block of column j; SMASK = tie bits of adjacent singleton pairs */
static ll P, Q; static int CLO; static FILE *fo, *fp;
static ll nmat = 0, npairs = 0, nvalid = 0, nnodes = 0;
static int cur[N]; static int DUMPALL=0;
static ll gcdll(ll a, ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ll t=a%b;a=b;b=t;} return a; }
/* incremental echelon basis over Q (integer rows, gcd-normalised) */
static ll basis[N+1][N]; static int piv[N+1];
static int reduce_add(int depth, int r){
  ll v[N]; for(int j=0;j<N;j++) v[j]=(r>>(N-1-j))&1;
  for(int b=0;b<depth;b++){ int pc=piv[b]; if(v[pc]==0) continue; ll a=basis[b][pc], c=v[pc];
    for(int j=0;j<N;j++) v[j]=a*v[j]-c*basis[b][j];
    ll g=0; for(int j=0;j<N;j++) g=gcdll(g,v[j]); if(g>1) for(int j=0;j<N;j++) v[j]/=g; }
  int pc=-1; for(int j=0;j<N;j++) if(v[j]){pc=j;break;}
  if(pc<0) return 0;
  memcpy(basis[depth],v,sizeof v); piv[depth]=pc; return 1;
}
static ll bareiss_det(ll A[N][N]){
  ll M[N][N]; memcpy(M,A,sizeof M); ll sign=1, prev=1;
  for(int k=0;k<N;k++){
    if(M[k][k]==0){ int s=-1; for(int i=k+1;i<N;i++) if(M[i][k]){s=i;break;} if(s<0) return 0;
      for(int j=0;j<N;j++){ll t=M[k][j];M[k][j]=M[s][j];M[s][j]=t;} sign=-sign; }
    for(int i=k+1;i<N;i++){ for(int j=k+1;j<N;j++) M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])/prev; M[i][k]=0; }
    prev=M[k][k];
  }
  return sign*M[N-1][N-1];
}

/* ---- Phi filter: reject a matrix if a column transposition (then row sort) gives a strictly smaller
   Phi = sum_i r_i 2^(N-1-i) (rows ascending). The Phi-minimiser of each orbit is doubly lexical and passes. */
static int PT[N*(N-1)/2][1<<N]; static int NPT=0; static ll nfilt=0;
static void init_pt(void){ for(int a=FIRSTS;a<N;a++) for(int b=a+1;b<N;b++){ for(int r=0;r<(1<<N);r++){ int ba=(r>>(N-1-a))&1, bb=(r>>(N-1-b))&1; int s=r&~((1<<(N-1-a))|(1<<(N-1-b))); s|=(bb<<(N-1-a))|(ba<<(N-1-b)); PT[NPT][r]=s; } NPT++; } }
static int cmpint(const void*a,const void*b){ return *(const int*)a-*(const int*)b; }
static int phi_ok(void){ ll phi=0; for(int i=0;i<N;i++) phi+=(ll)cur[i]<<(N-1-i);
  for(int t=0;t<NPT;t++){ int r[N]; for(int i=0;i<N;i++) r[i]=PT[t][cur[i]];
    for(int i=1;i<N;i++){ int v=r[i],k=i-1; while(k>=0&&r[k]>v){r[k+1]=r[k];k--;} r[k+1]=v; }
    ll p2=0; for(int i=0;i<N;i++) p2+=(ll)r[i]<<(N-1-i); if(p2<phi) return 0; }
  return 1; }
/* ---- membership: fractional covering. Dual LP max x.w s.t. w(L) <= 1 (L maximal allowed), w >= 0, dense tableau,
   Bland's rule, doubles. Primal lambda_L = -(reduced cost of slack L). Exact certificate: lambda' = ceil(lambda(1+1e-6)K)/K,
   K = 2^20, checked in integers: sum lambda' <= 1 and sum_L lambda'_L [e in L] >= x_e = y_e/D. */
static double DUMPTIGHT=0; /* env DUMPTIGHT=eps: also write instances with covering value > 1 - eps (for an outside re-check) */
static ll ncert=0, nunres=0, nfailc=0; static double minslack=9; static FILE *fb; static double CUR_V;
#define MAXL 130
/* note: with extra rows, cert/unres/failcand count individual (instance, extra-row choice) checks; allcert counts
   instances settled at once by the all-active-extra-rows certificate. */
static int topseg(int L){ /* within each block (columns low..high = chain bottom..top) the lost items form a top segment */
  for(int j=0;j+1<N;j++) if(BLK[j]==BLK[j+1] && ((L>>(N-1-j))&1) && !((L>>(N-2-j))&1)) return 0; return 1; }
static int TT=N; static int XR[1<<N], NXR=0; static ll nextra=0, nallcert=0;
static int member_rows(const int *rows, const int *c, int nr, const ll *y, ll D, int report);
static int member(const int *c, const ll *y, ll D){ /* tight rows only, or with extra rows (N < TT) */
  if(TT==N) return member_rows(cur,c,N,y,D,1);
  ll absdet = D/Q; int er[1<<N], ec[1<<N], ne=0;
  for(int k=0;k<NXR;k++){ int E=XR[k]; ll sy=0; for(int e=0;e<N;e++) if((E>>(N-1-e))&1) sy+=y[e];
    ll num=sy+P*absdet; ll cap=(num+D-1)/D; if(cap<__builtin_popcount(E)){ er[ne]=E; ec[ne]=(int)cap; ne++; } }
  int rows[TT], caps[TT]; for(int i=0;i<N;i++){rows[i]=cur[i];caps[i]=c[i];}
  /* shortcut: all active extra rows at once (fewer allowed sets); a certificate there certifies every choice */
  { int R2[N+(1<<N)], C2[N+(1<<N)]; for(int i=0;i<N;i++){R2[i]=cur[i];C2[i]=c[i];} for(int k=0;k<ne;k++){R2[N+k]=er[k];C2[N+k]=ec[k];}
    if(member_rows(R2,C2,N+ne,y,D,0)){ nallcert++; return 1; } }
  int need=TT-N; int idx[8]; for(int i=0;i<need;i++) idx[i]=0; int okall=1;
  if(ne==0) return member_rows(rows,caps,N,y,D,1);
  while(1){ nextra++; for(int i=0;i<need;i++){rows[N+i]=er[idx[i]];caps[N+i]=ec[idx[i]];}
    if(!member_rows(rows,caps,TT,y,D,1)) okall=0;
    int i=need-1; while(i>=0 && idx[i]==ne-1) i--; if(i<0) break; idx[i]++; for(int k=i+1;k<need;k++) idx[k]=idx[i]; }
  return okall; }
static int member_rows(const int *rows, const int *c, int nr, const ll *y, ll D, int report){
  int allowed[1<<N]; int nal=0;
  for(int L=0;L<(1<<N);L++){ int ok=topseg(L); if(ok) for(int j=0;j<nr;j++) if(__builtin_popcount(L&rows[j])>c[j]){ok=0;break;} allowed[L]=ok; }
  int ML[MAXL]; int m=0;
  for(int L=0;L<(1<<N);L++) if(allowed[L]){ int mx=1; for(int e=0;e<N;e++) if(!((L>>e)&1) && allowed[L|(1<<e)]){mx=0;break;} if(mx) ML[m++]=L; }
  (void)nal;
  double x[N]; for(int e=0;e<N;e++) x[e]=(double)y[e]/(double)D;   /* item e = bit N-1-e of a row code */
  int nc=N+m; static double T[MAXL+1][N+MAXL+1]; int basis_[MAXL];
  for(int i=0;i<m;i++){ for(int e=0;e<N;e++) T[i][e]=(ML[i]>>(N-1-e))&1; for(int k=0;k<m;k++) T[i][N+k]=(i==k); T[i][nc]=1; basis_[i]=N+i; }
  for(int e=0;e<N;e++) T[m][e]=x[e]; for(int k=0;k<m;k++) T[m][N+k]=0; T[m][nc]=0; /* row m: reduced costs d_j, value = -T[m][nc] */
  for(int it=0; it<10000; it++){
    int ent=-1; for(int j=0;j<nc;j++) if(T[m][j]>1e-11){ent=j;break;}
    if(ent<0) break;
    int lv=-1; double best=0; for(int i=0;i<m;i++) if(T[i][ent]>1e-11){ double r=T[i][nc]/T[i][ent]; if(lv<0||r<best-1e-13||(r<best+1e-13&&basis_[i]<basis_[lv])){best=r;lv=i;} }
    if(lv<0){ fprintf(stderr,"unbounded?\n"); exit(5);} 
    double pv=T[lv][ent]; for(int j=0;j<=nc;j++) T[lv][j]/=pv;
    for(int i=0;i<=m;i++) if(i!=lv && T[i][ent]!=0){ double f=T[i][ent]; for(int j=0;j<=nc;j++) T[i][j]-=f*T[lv][j]; }
    basis_[lv]=ent;
  }
  double V=-T[m][nc]; CUR_V=V;
  if(report && DUMPTIGHT>0 && V>1-DUMPTIGHT){ fprintf(fb,"TIGHT V=%.12f rows",V); for(int i=0;i<N;i++) fprintf(fb," %d",cur[i]); fprintf(fb," caps"); for(int i=0;i<nr;i++) fprintf(fb," %d",c[i]); fprintf(fb," allrows"); for(int i=0;i<nr;i++) fprintf(fb," %d",rows[i]); fprintf(fb,"\n"); }
  if(report && 1.0-V<minslack) minslack=1.0-V;
  if(V>1+1e-9){ if(!report) return 0; nfailc++; fprintf(fb,"FAILCAND V=%.12f rows",V); for(int i=0;i<N;i++) fprintf(fb," %d",cur[i]); fprintf(fb," caps"); for(int i=0;i<nr;i++) fprintf(fb," %d",c[i]); fprintf(fb," allrows"); for(int i=0;i<nr;i++) fprintf(fb," %d",rows[i]);
      fprintf(fb," w"); { double w[N]; for(int e=0;e<N;e++) w[e]=0; for(int i=0;i<m;i++) if(basis_[i]<N) w[basis_[i]]=T[i][nc]; for(int e=0;e<N;e++) fprintf(fb," %.12f",w[e]); } fprintf(fb,"\n"); fflush(fb); return 0; }
  const ll K=1LL<<20; ll num[MAXL]; ll tot=0;
  for(int i=0;i<m;i++){ double lam=-T[m][N+i]; if(!(lam>=0)) lam=0; if(lam>2.0) lam=2.0; /* guard: 0 <= num[i] <= 2^21+3, no overflow, NaN -> 0 */ num[i]=(ll)ceil(lam*(1+1e-6)*(double)K); tot+=num[i]; }
  int ok = tot<=K;
  for(int e=0;e<N && ok;e++){ __int128 cov=0; for(int i=0;i<m;i++) if((ML[i]>>(N-1-e))&1) cov+=num[i]; if(cov*(__int128)D < (__int128)y[e]*K) ok=0; }
  if(ok){ if(report) ncert++; return 1; }
  if(!report) return 0;
  nunres++; fprintf(fb,"UNRESOLVED V=%.12f rows",V); for(int i=0;i<N;i++) fprintf(fb," %d",cur[i]); fprintf(fb," caps"); for(int i=0;i<nr;i++) fprintf(fb," %d",c[i]); fprintf(fb," allrows"); for(int i=0;i<nr;i++) fprintf(fb," %d",rows[i]); fprintf(fb,"\n"); fflush(fb);
  return 0;
}
static void leaf(void){
  if(!phi_ok()){ nfilt++; return; }
  ll A[N][N]; for(int i=0;i<N;i++) for(int j=0;j<N;j++) A[i][j]=(cur[i]>>(N-1-j))&1;
  ll det=bareiss_det(A); if(det==0){ fprintf(stderr,"singular leaf?\n"); exit(2);} nmat++;
  /* double inverse */
  double B[N][2*N]; for(int i=0;i<N;i++){ for(int j=0;j<N;j++){B[i][j]=(double)A[i][j]; B[i][N+j]=(i==j);} }
  for(int c=0;c<N;c++){ int pr=c; for(int r=c+1;r<N;r++) if(fabs(B[r][c])>fabs(B[pr][c])) pr=r;
    if(pr!=c) for(int j=0;j<2*N;j++){double t=B[c][j];B[c][j]=B[pr][j];B[pr][j]=t;}
    double pv=B[c][c]; for(int j=0;j<2*N;j++) B[c][j]/=pv;
    for(int r=0;r<N;r++) if(r!=c && B[r][c]!=0){ double f=B[r][c]; for(int j=0;j<2*N;j++) B[r][j]-=f*B[c][j]; } }
  ll adj[N][N]; /* adj[e][j] = det * inv[e][j] */
  for(int e=0;e<N;e++) for(int j=0;j<N;j++) adj[e][j]=llround(B[e][N+j]*(double)det);
  for(int i=0;i<N;i++) for(int j=0;j<N;j++){ ll s=0; for(int e=0;e<N;e++) s+=A[i][e]*adj[e][j]; if(s!=(i==j?det:0)){ fprintf(stderr,"adj verify fail\n"); exit(3);} }
  ll D=Q*det; int sg=1; if(D<0){D=-D; sg=-1;}
  /* odometer over caps */
  if(DUMPALL){ for(int i=0;i<N;i++) fprintf(fo,"%d ",cur[i]); fprintf(fo,"M\n"); }
  int lo[N], hi[N], c[N]; for(int j=0;j<N;j++){ lo[j]=CLO; hi[j]=W[0]; }
  for(int j=0;j<N;j++){ hi[j]=__builtin_popcount(cur[j])-1; if(hi[j]<lo[j]) return; c[j]=lo[j]; }
  ll y[N]; for(int e=0;e<N;e++){ ll s=0; for(int j=0;j<N;j++) s+=adj[e][j]*(Q*c[j]-P); y[e]=sg*s; }
  while(1){
    npairs++;
    int ok=1; for(int e=0;e<N;e++) if(y[e]<=0 || y[e]>=D || (e+1<N && BLK[e]==BLK[e+1] && y[e]>=y[e+1])){ok=0;break;}
    if(ok){ nvalid++; if(fo) { for(int i=0;i<N;i++) fprintf(fo,"%d ",cur[i]); fprintf(fo," "); for(int i=0;i<N;i++) fprintf(fo,"%d ",c[i]); fprintf(fo,"\n"); } member(c,y,D); }
    int j=0; while(j<N && c[j]==hi[j]){ for(int e=0;e<N;e++) y[e]-=sg*adj[e][j]*Q*(c[j]-lo[j]); c[j]=lo[j]; j++; }
    if(j==N) break;
    c[j]++; for(int e=0;e<N;e++) y[e]+=sg*adj[e][j]*Q;
  }
}
static void dfs(int depth, int start, int tie){
  nnodes++;
  if(depth==N){ leaf(); return; }
  for(int k=start;k<NR;k++){ int r=ROW[k];
    if(tie & VIOL[r]) continue;
    if(!reduce_add(depth,r)) continue;
    cur[depth]=r; dfs(depth+1,k+1,tie & ~UNTIE[r]);
  }
}
int main(int argc, char **argv){
  if(argc<9){fprintf(stderr,"args: p q minw lo hi outfile progressfile sizes(comma, non-singletons first)\n");return 1;}
  if(argc>9) TT=atoi(argv[9]); if(TT<N||TT>N+7){fprintf(stderr,"bad t\n");return 1;}
  { char *s=argv[8]; int col=0; while(*s){ int b=atoi(s); BSZ[NB]=b; for(int i=0;i<b;i++) BLK[col++]=NB; NB++; while(*s && *s!=',') s++; if(*s) s++; }
    if(col!=N){fprintf(stderr,"sizes must sum to N\n");return 1;} FIRSTS=N; for(int j=N-1;j>=0 && BSZ[BLK[j]]==1;j--) FIRSTS=j;
    for(int j=0;j<N;j++) if(BSZ[BLK[j]]==1 && j<FIRSTS){fprintf(stderr,"singletons must come last\n");return 1;}
    for(int j=FIRSTS;j+1<N;j++) SMASK|=1<<j; }
  P=atoll(argv[1]); Q=atoll(argv[2]); int minw=atoi(argv[3]); long lo=atol(argv[4]), hi=atol(argv[5]);
  CLO=(int)(P/Q)+1; /* c_j > theta, theta not an integer assumed */
  if(P%Q==0){fprintf(stderr,"integer theta not supported\n");return 1;}
  if(getenv("DUMPALL")) DUMPALL=1; if(getenv("DUMPTIGHT")) DUMPTIGHT=atof(getenv("DUMPTIGHT"));
  NR=0; for(int r=0;r<(1<<N);r++) if(__builtin_popcount(r)>=minw){ int cnt[16]={0}, bad=0; for(int j=0;j<N;j++) if((r>>(N-1-j))&1){ if(++cnt[BLK[j]]>1) bad=1; } if(!bad) ROW[NR++]=r; }
  for(int r=0;r<(1<<N);r++) if(__builtin_popcount(r)>=2){ int cnt[16]={0}, bad=0; for(int j=0;j<N;j++) if((r>>(N-1-j))&1){ if(++cnt[BLK[j]]>1) bad=1; } if(!bad) XR[NXR++]=r; }
  for(int r=0;r<(1<<N);r++){ int L=0,R=0; for(int j=0;j<N-1;j++){ if((r>>(N-1-j))&1) L|=1<<j; if((r>>(N-2-j))&1) R|=1<<j; } VIOL[r]=L&~R; UNTIE[r]=~L&R&FULLM; W[r]=__builtin_popcount(r); }
  /* depth-2 units */
  int (*U)[3]=malloc(sizeof(int[3])*NR*NR); long nu=0;
  for(int a=0;a<NR;a++){ int r=ROW[a]; if(SMASK & VIOL[r]) continue; int t1=SMASK&~UNTIE[r];
    for(int b=a+1;b<NR;b++){ int s=ROW[b]; if(t1 & VIOL[s]) continue; /* rank 2 automatic for distinct nonzero 0/1 rows */
      U[nu][0]=a; U[nu][1]=b; U[nu][2]=t1&~UNTIE[s]; nu++; } }
  if(hi<0||hi>nu) hi=nu;
  fo = getenv("DUMPINST") ? fopen(argv[6],"a") : NULL; fb=fopen(argv[6],"a"); fp=fopen(argv[7],"a"); init_pt();
  fprintf(fp,"START N=%d t=%d sizes=%s theta",N,TT,argv[8]);fprintf(fp,"=%lld/%lld minw=%d rows=%d units=%ld lo=%ld hi=%ld\n",P,Q,minw,NR,nu,lo,hi); fflush(fp);
  time_t t0=time(NULL);
  for(long u=lo;u<hi;u++){
    int a=U[u][0], b=U[u][1];
    if(!reduce_add(0,ROW[a])||!reduce_add(1,ROW[b])){ fprintf(stderr,"bad unit\n"); return 4; }
    cur[0]=ROW[a]; cur[1]=ROW[b];
    dfs(2,b+1,U[u][2]);
    if(fo) fflush(fo);
    fprintf(fp,"UNIT %ld done rows %d %d filtered %lld matrices %lld pairs %lld valid %lld cert %lld unres %lld failcand %lld allcert %lld extrachecks %lld minslack %.6g nodes %lld elapsed %ld\n",u,ROW[a],ROW[b],nfilt,nmat,npairs,nvalid,ncert,nunres,nfailc,nallcert,nextra,minslack,nnodes,(long)(time(NULL)-t0)); fflush(fp);
  }
  fprintf(fp,"DONE lo=%ld hi=%ld filtered %lld matrices %lld pairs %lld valid %lld cert %lld unres %lld failcand %lld allcert %lld extrachecks %lld minslack %.6g nodes %lld elapsed %ld\n",lo,hi,nfilt,nmat,npairs,nvalid,ncert,nunres,nfailc,nallcert,nextra,minslack,nnodes,(long)(time(NULL)-t0));
  fclose(fp); fclose(fb); if(fo) fclose(fo); return 0;
}
