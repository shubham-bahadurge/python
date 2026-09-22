#include<iostream>
using namespace std;
char ff (char ch){
    if(ch == 'z')
    {return'a';}
    else{return ch+1;}
}
int polidrom(int n){
    int num =n;
    int r =0;
    while(n>0){
        int lastd = n%10;
        r = r*10 +lastd;
        n=n/10;

    }
    if(r==num)
    {cout<<"polidrom";}
    else{cout<<"not poldrom";}
return 0;

}
int main (){
    cout<<ff('z');
    
}