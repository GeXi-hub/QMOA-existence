#include <vector>
#include <array>
#include <iostream>
#include <cassert>
using namespace std;
int mod(int x,int q){x%=q;return x<0?x+q:x;}
int main(){
for(int p:{5,7}){
 int q=2*p,N=4*p;
 vector<int> u,A,B,C;
 if(p==5){u={0,0,1,4,2,1,3,4,3,2};A={2,0,1,1,2,0,1,0,3,0};B={2,3,2,1,0,2,3,0,1,0};C={3,3,1,1,0,3,1,3,1,0};}
 else{u={0,5,4,6,1,3,5,0,2,3,1,6,4,2};A={0,1,1,0,0,1,3,3,0,1,2,2,1,2};B={0,2,1,2,3,2,1,1,3,2,1,0,1,2};C={1,2,2,0,0,2,2,3,0,2,0,0,2,0};}
 int checks=0;
 for(int ell=0;ell<q;ell++){
 vector<array<int,6>> pts;
 for(int b=0;b<q;b++)for(int w=0;w<q;w++)for(int y=0;y<q;y++)for(int r=0;r<q;r++){
 int c=mod(ell+r-b,q),v=mod(y-w,q),j=mod(ell+v,q),x=mod(r-v,q),nb=mod(-b,q),a0=nb%p,bb=j%2,cc=x%2,idx=(nb%2)*p+a0;
 int exp=p*(A[idx]*bb+B[idx]*cc+C[idx]*bb*cc)+4*(u[idx]*(j%p)+(a0+bb)*(x%p)+(a0-u[idx])*bb);
 int uu=mod(y-r,q);
 exp=mod(exp+uu*uu-2*v*v+4*uu*v,N);
 pts.push_back({b,c,w,y,r,exp});
 }
 for(int i=0;i<5;i++)for(int k=i+1;k<5;k++){
  vector<vector<pair<int,int>>> groups(q*q*q);
  for(auto t:pts){int z=0;for(int f=0;f<5;f++)if(f!=i&&f!=k)z=z*q+t[f];groups[z].push_back({t[i]*q+t[k],t[5]});}
  int dim=q*q;
  vector<int> mat(dim*dim*N);
  for(auto &g:groups)for(auto a:g)for(auto b:g)mat[(a.first*dim+b.first)*N+mod(a.second-b.second,N)]++;
  for(int a=0;a<dim;a++)for(int b=0;b<dim;b++){
    auto m=&mat[(a*dim+b)*N];
    if(a==b){assert(m[0]==q*q);for(int t=1;t<N;t++)assert(m[t]==0);}
    else for(int t=0;t<2*p-2;t++)assert((m[t]-m[t+2*p])+(m[t+2]-m[t+2+2*p])==0);
  }checks++;
 }
 }
 cout<<"q="<<q<<" exact two-subsystem reductions checked: "<<checks<<endl;
}
}
