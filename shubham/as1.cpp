#include <iostream>
using namespace std;
void printarr(int *arr ,int n){
    int maxx = 0;
    for (int i =0; i<n;i++){
        for(int j =i;j<n;j++){
            int res = 0;
        for(int k =i ;k<=j;k++){
            res += arr[k];
           
        }cout <<res;
        maxx = max(maxx,res);
            cout<<";";
        }cout<<endl;
    }
    cout<<maxx;
}
int main()
{
 int ss[]= {1,2,3,4,5};
 int n =sizeof(ss)/sizeof(int);
printarr(ss,n);
return 0;

}


