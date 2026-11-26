// g++ -O2 -std=c++17 reduce.cpp -lgmpxx -lgmp -o reduce
// Read nearest integers to 2^scale times the real and imaginary parts.
// The final checks on the basis, Gram determinants and height bound are exact.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <stdexcept>
#include <string>
#include <algorithm>
#include <fstream>
using std::vector;
using Matrix = vector<vector<mpz_class>>;
mpz_class dot(const vector<mpz_class> &a, const vector<mpz_class> &b) {
    mpz_class v=0;
    for (size_t i=0;i<a.size();++i) mpz_addmul(v.get_mpz_t(), a[i].get_mpz_t(), b[i].get_mpz_t());
    return v;
}
mpz_class div_exact(const mpz_class& x, const mpz_class& y) {
    if (!mpz_divisible_p(x.get_mpz_t(), y.get_mpz_t())) throw std::runtime_error("inexact division");
    mpz_class v; mpz_divexact(v.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t()); return v;
}
// Bareiss leading principal minors of a positive definite Gram matrix.
vector<mpz_class> minors(Matrix a) {
    int n=a.size(); vector<mpz_class> d{1};
    for(int k=0;k<n;k++) {
        auto pivot=a[k][k], prev=d.back(); d.push_back(pivot);
        if (pivot<=0) throw std::runtime_error("Gram not positive definite");
        for (int i=k+1;i<n;i++) for (int j=i;j<n;j++) {
            a[i][j]=div_exact(pivot*a[i][j]-a[i][k]*a[k][j],prev);
            a[j][i]=a[i][j];
        }
    }
    return d;
}
mpz_class det(Matrix a) {
    int n=a.size(), sign=1; mpz_class prev=1;
    for (int k=0;k<n-1;k++) {
        if(a[k][k]==0){
            int i=k+1; while(i<n && a[i][k]==0)++i;
            if (i==n) return 0;
            swap(a[k],a[i]); sign=-sign;
        }
        auto pivot=a[k][k];
        for (int i=k+1;i<n;i++) for (int j=k+1;j<n;j++)
            a[i][j]=div_exact(pivot*a[i][j]-a[i][k]*a[k][j],prev);
        prev=pivot;
    }
    return sign*a[n-1][n-1];
}
int main(int argc, char** argv){
    int n,scale; if (!(std::cin>>n>>scale) || n<1) return 1;
    mpf_set_default_prec(2*scale+1024);
    vector<mpz_class> r(n),im(n); Matrix b(n,vector<mpz_class>(n+2));
    for(int i=0;i<n;i++){if(!(std::cin>>r[i]>>im[i]))return 1;b[i][i]=1;b[i][n]=r[i];b[i][n+1]=im[i];}
    vector<vector<mpf_class>> mu(n,vector<mpf_class>(n));
    vector<mpf_class> sq(n);
    for(int i=0;i<n;i++) for(int j=0;j<=i;j++){
        mpf_class v(dot(b[i],b[j]));
        for(int l=0;l<j;l++) v-=mu[i][l]*mu[j][l]*sq[l];
        if(i==j){sq[i]=v;if(v<=0)throw std::runtime_error("raise precision");}
        else mu[i][j]=v/sq[j];
    }
    // Floating LLL proposes the basis; correctness does not depend upon LLL quality.
    int k=1;long steps=0;
    while(k<n){
        steps++;
        for(int j=k-1;j>=0;j--){
            mpf_class rf=floor(mu[k][j]+0.5); mpz_class q(rf);
            if(q==0) continue;
            for(int l=0;l<n+2;l++) mpz_submul(b[k][l].get_mpz_t(),q.get_mpz_t(),b[j][l].get_mpz_t());
            for(int l=0;l<j;l++) mu[k][l]-=rf*mu[j][l];
            mu[k][j]-=rf;
        }
        mpf_class x=mu[k][k-1], beta=sq[k]+x*x*sq[k-1];
        if(beta>=0.95*sq[k-1]) {++k;continue;}
        if(beta<=0) throw std::runtime_error("raise precision at swap");
        mpf_class nx=x*sq[k-1]/beta;
        sq[k]*=sq[k-1]/beta;sq[k-1]=beta;
        std::swap(b[k],b[k-1]);
        for(int l=0;l<k-1;l++) std::swap(mu[k][l],mu[k-1][l]);
        mu[k][k-1]=nx;
        for(int i=k+1;i<n;i++){
            mpf_class old=mu[i][k];mu[i][k]=mu[i][k-1]-x*old;
            mu[i][k-1]=old+nx*mu[i][k];
        }
        k=std::max(1,k-1);
    }
    Matrix g(n,vector<mpz_class>(n)), tr(n,vector<mpz_class>(n));
    for(int i=0;i<n;i++){
        std::copy_n(b[i].begin(),n,tr[i].begin());
        if(dot(tr[i],r)!=b[i][n] || dot(tr[i],im)!=b[i][n+1]) throw std::runtime_error("bad lattice coordinates");
        for(int j=0;j<=i;j++) g[i][j]=g[j][i]=dot(b[i],b[j]);
    }
    auto determinant=det(tr); if(abs(determinant)!=1)throw std::runtime_error("nonunimodular basis");
    if (argc==2) {
        std::ofstream out(argv[1]);
        if(!out) throw std::runtime_error("cannot open certificate path");
        out<<n<<" "<<scale<<"\n";
        for(const auto& row:tr){for(const auto& c:row) out<<c<<" ";out<<"\n";}
    }
    auto d=minors(g);
    // strict inequality (2n+n^2) H^2 * Delta[i] < 2 Delta[i+1]
    mpz_class minH;
    int worst=0;
    for(int i=0;i<n;i++){
        mpz_class ratio=(2*d[i+1]-1)/((n*n+2*n)*d[i]), h;
        mpz_sqrt(h.get_mpz_t(),ratio.get_mpz_t());
        if(i==0 || h<minH){minH=h;worst=i;}
    }
    std::cout<<"monomials="<<n<<" scale_bits="<<scale<<" steps="<<steps<<" unimodular_det="<<determinant<<" worst_index="<<worst<<" certified_height="<<minH<<"\n";
}
