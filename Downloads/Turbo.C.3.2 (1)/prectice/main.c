#include <stdio.h>
#include <stdlib.h>

int main()
{
    char ch;
    printf("enter the charecter =");
    scanf("%c",&ch);

    if((ch>='a'&&ch<='z')||(ch>='A'&&ch<='Z'))
    {
        if(ch=='a'||ch=='e'||ch=='i'||ch=='o'||ch=='u'||ch=='A'||ch=='E'||ch=='I'||ch=='O'||ch=='u')
        {
            printf("%c cerecter is vowwel.",ch);
        }
        else
        {
            printf("%c cerecter is consonet.",ch);
        }
    }
    else
    {
        printf("enter a cerecter.");
    }
    return 0;
}
