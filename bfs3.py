#include <stdio.h>
#define MAX 20

int graph[MAX][MAX], visited[MAX], parent[MAX];
int n;

// Print evacuation path
void printPath(int destination)
{
    int path[MAX], count = 0, temp = destination;

    while (temp != -1)
    {
        path[count++] = temp;
        temp = parent[temp];
    }

    for (int i = count - 1; i >= 0; i--)
    {
        printf("%d", path[i]);
        if (i > 0)
            printf(" -> ");
    }

    printf("\nNumber of edges: %d\n", count - 1);
}

// BFS - Shortest path
void BFS(int source, int destination)
{
    int queue[MAX], front = 0, rear = 0, found = 0;

    for (int i = 0; i < n; i++)
    {
        visited[i] = 0;
        parent[i] = -1;
    }

    visited[source] = 1;
    queue[rear++] = source;

    printf("\nBFS Traversal: ");

    while (front < rear)
    {
        int current = queue[front++];
        printf("%d ", current);

        if (current == destination)
        {
            found = 1;
            break;
        }

        for (int i = 0; i < n; i++)
        {
            if (graph[current][i] && !visited[i])
            {
                visited[i] = 1;
                parent[i] = current;
                queue[rear++] = i;
            }
        }
    }

    if (found)
    {
        printf("\nBFS Evacuation Path: ");
        printPath(destination);
    }
    else
        printf("\nNo path found using BFS.\n");
}

// DFS - Recursive
int DFS(int current, int destination)
{
    visited[current] = 1;
    printf("%d ", current);

    if (current == destination)
        return 1;

    for (int i = 0; i < n; i++)
    {
        if (graph[current][i] && !visited[i])
        {
            parent[i] = current;

            if (DFS(i, destination))
                return 1;
        }
    }

    return 0;
}

// Perform DFS
void performDFS(int source, int destination)
{
    for (int i = 0; i < n; i++)
    {
        visited[i] = 0;
        parent[i] = -1;
    }

    printf("\nDFS Traversal: ");

    if (DFS(source, destination))
    {
        printf("\nDFS Evacuation Path: ");
        printPath(destination);
    }
    else
        printf("\nNo path found using DFS.\n");
}

int main()
{
    int edges, u, v, source, destination, choice;

    printf("===== CAMPUS EVACUATION SYSTEM =====\n");

    printf("Enter number of buildings: ");
    scanf("%d", &n);

    if (n <= 0 || n > MAX)
        return 1;

    printf("Enter number of corridors: ");
    scanf("%d", &edges);

    for (int i = 0; i < edges; i++)
    {
        scanf("%d %d", &u, &v);

        if (u < 0 || u >= n || v < 0 || v >= n || u == v)
            return 1;

        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    printf("Enter source building: ");
    scanf("%d", &source);

    printf("Enter safe assembly point: ");
    scanf("%d", &destination);

    if (source < 0 || source >= n ||
        destination < 0 || destination >= n)
        return 1;

    do
    {
        printf("\n===== MENU =====\n");
        printf("1. BFS Evacuation Route\n");
        printf("2. DFS Evacuation Route\n");
        printf("3. Compare BFS and DFS\n");
        printf("4. Exit\n");

        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
            case 1:
                BFS(source, destination);
                break;

            case 2:
                performDFS(source, destination);
                break;

            case 3:
                printf("\n--- BFS ---");
                BFS(source, destination);

                printf("\n--- DFS ---");
                performDFS(source, destination);

                printf("\n--- COMPARISON ---\n");
                printf("BFS finds the shortest path.\n");
                printf("DFS does not guarantee shortest path.\n");
                break;

            case 4:
                printf("Exiting program.\n");
                break;

            default:
                printf("Invalid choice!\n");
        }

    } while (choice != 4);

    return 0;
}
