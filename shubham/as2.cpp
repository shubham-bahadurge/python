#include<iostream>
using namespace std;
int main (){
int n=4;
int power =1;
int result = 0;
while(n>0){
int lastdig = n %2;
result += lastdig * power;

n=n/2;
power=power*10;
}cout <<result;

    return 0;
}
