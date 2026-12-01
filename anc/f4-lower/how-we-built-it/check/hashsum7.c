/* hashsum7.c (lead, run 2026-11-30-2246): reads enum7 output lines "i0 .. i6 size" (stdin) and prints, per chunk key
   (m1, m2) = (i1, i2): orbits, labelled sum, hashsum = sum of (i0 + 120 i1 + ... + 120^6 i6) mod 2^64; the same columns as
   attempts/enum-indep/result/chunks_t5.tsv, so the two independently written enumerators can be compared per chunk. */
#include <stdio.h>
#include <stdint.h>
static uint64_t cnt[120][120], hs[120][120]; static unsigned long long lab[120][120];
int main(void){ long long a[8]; uint64_t tot=0;
  while (scanf("%lld %lld %lld %lld %lld %lld %lld %lld",&a[0],&a[1],&a[2],&a[3],&a[4],&a[5],&a[6],&a[7])==8){
    uint64_t h=0,p=1; for(int i=0;i<7;i++){ h+= (uint64_t)a[i]*p; p*=120; }
    cnt[a[1]][a[2]]++; lab[a[1]][a[2]]+=(unsigned long long)a[7]; hs[a[1]][a[2]]+=h; tot++; }
  for(int x=0;x<120;x++) for(int y=0;y<120;y++) if(cnt[x][y]) printf("%d\t%d\t%llu\t%llu\t%llu\n",x,y,(unsigned long long)cnt[x][y],lab[x][y],(unsigned long long)hs[x][y]);
  fprintf(stderr,"lines %llu\n",(unsigned long long)tot); return 0; }
