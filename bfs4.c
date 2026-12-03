#include <stdio.h>

#define MAX 20

int adj[MAX][MAX];
int visited[MAX];
int n;

// Hospital locations
char *locations[MAX] = {
    "Pharmacy",
    "Reception",
    "Corridor A",
    "Ward A",
    "Lift",
    "Corridor B",
    "Patient Room"
};

// BFS using Queue
void BFS(int start, int goal) {
    int queue[MAX], front = 0, rear = 0;
    int parent[MAX];
    int count = 0;

    for (int i = 0; i < n; i++) {
        visited[i] = 0;
        parent[i] = -1;
    }

    queue[rear++] = start;
    visited[start] = 1;

    printf("\nBFS Visited Locations:\n");

    while (front < rear) {
        int current = queue[front++];
        count++;

        printf("%s -> ", locations[current]);

        if (current == goal)
            break;

        for (int i = 0; i < n; i++) {
            if (adj[current][i] == 1 && !visited[i]) {
                visited[i] = 1;
                parent[i] = current;
                queue[rear++] = i;
            }
        }
    }

    // Display shortest route
    int path[MAX], len = 0;
    int temp = goal;

    if (!visited[goal]) {
        printf("\nNo route found!\n");
        return;
    }

    while (temp != -1) {
        path[len++] = temp;
        temp = parent[temp];
    }

    printf("\n\nBFS Final Route:\n");

    for (int i = len - 1; i >= 0; i--) {
        printf("%s", locations[path[i]]);
        if (i > 0)
            printf(" -> ");
    }

    printf("\nNodes Explored: %d\n", count);
}

// DFS using Recursion
int dfsCount;
int dfsParent[MAX];

int DFSUtil(int current, int goal) {
    visited[current] = 1;
    dfsCount++;

    printf("%s -> ", locations[current]);

    if (current == goal)
        return 1;

    for (int i = 0; i < n; i++) {
        if (adj[current][i] == 1 && !visited[i]) {
            dfsParent[i] = current;

            if (DFSUtil(i, goal))
                return 1;
        }
    }

    return 0;
}

void DFS(int start, int goal) {
    for (int i = 0; i < n; i++) {
        visited[i] = 0;
        dfsParent[i] = -1;
    }

    dfsCount = 0;

    printf("\nDFS Visited Locations:\n");

    if (!DFSUtil(start, goal)) {
        printf("\nNo route found!\n");
        return;
    }

    // Display route
    int path[MAX], len = 0;
    int temp = goal;

    while (temp != -1) {
        path[len++] = temp;
        temp = dfsParent[temp];
    }

    printf("\n\nDFS Final Route:\n");

    for (int i = len - 1; i >= 0; i--) {
        printf("%s", locations[path[i]]);
        if (i > 0)
            printf(" -> ");
    }

    printf("\nNodes Explored: %d\n", dfsCount);
}

int main() {
    n = 7;

    // Hospital connectivity (Undirected Graph)

    adj[0][1] = adj[1][0] = 1;
    adj[0][2] = adj[2][0] = 1;
    adj[1][3] = adj[3][1] = 1;
    adj[2][4] = adj[4][2] = 1;
    adj[3][5] = adj[5][3] = 1;
    adj[4][5] = adj[5][4] = 1;
    adj[5][6] = adj[6][5] = 1;

    int choice, start = 0, goal = 6;

    do {
        printf("\n===== HOSPITAL DELIVERY ROBOT =====\n");
        printf("1. Display Hospital Locations\n");
        printf("2. Perform BFS\n");
        printf("3. Perform DFS\n");
        printf("4. Compare BFS and DFS\n");
        printf("5. Exit\n");

        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("\nHospital Locations:\n");
                for (int i = 0; i < n; i++)
                    printf("%d. %s\n", i, locations[i]);
                break;

            case 2:
                BFS(start, goal);
                break;

            case 3:
                DFS(start, goal);
                break;

            case 4:
                printf("\nBFS explores nodes level by level.\n");
                printf("DFS explores nodes depth-wise.\n");
                printf("BFS guarantees shortest path in an unweighted graph.\n");
                printf("DFS does not guarantee shortest path.\n");
                printf("Run options 2 and 3 to compare explored nodes.\n");
                break;

            case 5:
                printf("\nExiting program...\n");
                break;

            default:
                printf("\nInvalid choice! Try again.\n");
        }

    } while (choice != 5);

    return 0;
}
