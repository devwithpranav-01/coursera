#include <stdio.h>

#define MAX 10

int graph[MAX][MAX] = {0};
int visited[MAX];
int n = 8;

char *building[] = {
    "Main Building",
    "Computer Department",
    "Mechanical Department",
    "Library",
    "Science Block",
    "Cafeteria",
    "Auditorium",
    "Safe Assembly Point"
};

int bfsPath[MAX], bfsLen = 0;
int dfsPath[MAX], dfsLen = 0;


// Initialize undirected graph
void initialize()
{
    graph[0][1] = graph[1][0] = 1;
    graph[0][2] = graph[2][0] = 1;
    graph[1][3] = graph[3][1] = 1;
    graph[1][4] = graph[4][1] = 1;
    graph[2][5] = graph[5][2] = 1;
    graph[3][6] = graph[6][3] = 1;
    graph[4][6] = graph[6][4] = 1;
    graph[5][6] = graph[6][5] = 1;
    graph[6][7] = graph[7][6] = 1;
}


// Display graph
void displayGraph()
{
    printf("\nCampus Graph:\n");

    for(int i = 0; i < n; i++)
    {
        printf("%s: ", building[i]);

        for(int j = 0; j < n; j++)
        {
            if(graph[i][j])
                printf("%s, ", building[j]);
        }

        printf("\n");
    }
}


// BFS Algorithm
void BFS(int start, int goal)
{
    int queue[MAX], parent[MAX];
    int front = 0, rear = 0;
    int traversal[MAX], count = 0;

    for(int i = 0; i < n; i++)
    {
        visited[i] = 0;
        parent[i] = -1;
    }

    queue[rear++] = start;
    visited[start] = 1;

    while(front < rear)
    {
        int current = queue[front++];

        traversal[count++] = current;

        if(current == goal)
            break;

        for(int i = 0; i < n; i++)
        {
            if(graph[current][i] && !visited[i])
            {
                visited[i] = 1;
                parent[i] = current;
                queue[rear++] = i;
            }
        }
    }

    if(!visited[goal])
    {
        printf("\nNo route found using BFS.\n");
        bfsLen = 0;
        return;
    }

    int current = goal;

    while(current != -1)
    {
        bfsPath[bfsLen++] = current;
        current = parent[current];
    }

    printf("\nBFS Traversal Sequence:\n");

    for(int i = 0; i < count; i++)
        printf("%s -> ", building[traversal[i]]);

    printf("\n\nBFS Evacuation Path:\n");

    for(int i = bfsLen - 1; i >= 0; i--)
        printf("%s -> ", building[bfsPath[i]]);

    printf("\nNumber of Edges: %d\n", bfsLen - 1);
}


// DFS Algorithm
int DFS(int current, int goal)
{
    visited[current] = 1;

    printf("%s -> ", building[current]);

    dfsPath[dfsLen++] = current;

    if(current == goal)
        return 1;

    for(int i = 0; i < n; i++)
    {
        if(graph[current][i] && !visited[i])
        {
            if(DFS(i, goal))
                return 1;
        }
    }

    dfsLen--;
    return 0;
}


// Perform DFS
void performDFS(int start, int goal)
{
    dfsLen = 0;

    for(int i = 0; i < n; i++)
        visited[i] = 0;

    printf("\nDFS Traversal Sequence:\n");

    int found = DFS(start, goal);

    if(found)
    {
        printf("\n\nDFS Evacuation Path:\n");

        for(int i = 0; i < dfsLen; i++)
            printf("%s -> ", building[dfsPath[i]]);

        printf("\nNumber of Edges: %d\n", dfsLen - 1);
    }
    else
        printf("\nNo route found using DFS.\n");
}


// Main function
int main()
{
    int start = 0;
    int goal = 7;

    initialize();

    printf("====================================\n");
    printf(" CAMPUS FIRE EVACUATION SYSTEM\n");
    printf("====================================\n");

    printf("\nSource: %s", building[start]);
    printf("\nDestination: %s\n", building[goal]);

    displayGraph();

    printf("\n========== BFS ==========\n");
    BFS(start, goal);

    printf("\n========== DFS ==========\n");
    performDFS(start, goal);

    printf("\n========== COMPARISON ==========\n");

    if(bfsLen > 0 && dfsLen > 0)
    {
        printf("BFS Path Length: %d edges\n", bfsLen - 1);
        printf("DFS Path Length: %d edges\n", dfsLen - 1);

        printf("\nBFS guarantees the shortest path "
               "in an unweighted graph.\n");
    }

    return 0;
}
