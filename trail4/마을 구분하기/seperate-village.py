import sys
from collections import deque
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
visited = [[0]*n for _ in range(n)]
dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

# Please write your code here.

def bfs(x, y):

    q = deque()
    q.append([x, y])
    pp = 1

    while q:
        x, y = q.popleft()
        visited[x][y] = 1

        for i in range(4):
            nx = x+dx[i]
            ny = y+dy[i]
            
            if (0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 1 and not visited[nx][ny]):
                q.append([nx, ny])
                visited[nx][ny] = 1
                pp += 1
    
    return pp
res = 0
cnt = []

for i in range(n):
    for j in range(n):
        if grid[i][j] and not visited[i][j]:
            cnt.append(bfs(i, j))
            res += 1
cnt.sort()

print(res)
if cnt:
    print('\n'.join(map(str, cnt)))