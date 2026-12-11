#include <stdio.h>
#include <stdlib.h>

void main()
{

    // cree deux activiter paralléle dont chaune imprime ses attribus (PID,USER...)
    // utliser la primitive fork d'unix

    int PID = fork();

    if (PID < 0)
    {
        printf("X");
    }
    else if (PID == 0)
    {
        printf("Processus fils\n");
        printf("PID: %d\n", getpid());
        printf("UID: %d\n", getuid());
        printf("PPID: %d\n", getppid());
    }
    else
    {
        printf("Processus pére\n");
        printf("PID: %d\n", getpid());
        printf("UID: %d\n", getuid());
        printf("PPID: %d\n", getppid());
    }

    return EXIT_SUCCESS;
}