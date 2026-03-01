import pygame
import heapq
import math
import random
import time

ROWS = int(input("Enter rows: "))
COLS = int(input("Enter columns: "))
DENSITY = float(input("Obstacle density (0.0 - 0.5): "))

CELL = 30
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL + 70

WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,200,0)
RED = (200,0,0)
BLUE = (0,0,255)
LIGHT_BLUE = (100,180,255)
YELLOW = (255,255,0)
GRAY = (200,200,200)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Q6 Dynamic Pathfinding")
font = pygame.font.SysFont(None, 24)
clock = pygame.time.Clock()

def manhattan(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def euclidean(a,b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def neighbors(node):
    r,c = node
    for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
        nr,nc = r+dr,c+dc
        if 0<=nr<ROWS and 0<=nc<COLS:
            yield (nr,nc)

def draw(grid, visited, frontier, path, algo, heur, nodes, cost, exec_time):
    screen.fill(WHITE)

    for r in range(ROWS):
        for c in range(COLS):
            color = BLACK if grid[r][c]==1 else WHITE
            pygame.draw.rect(screen,color,(c*CELL,r*CELL,CELL,CELL))
            pygame.draw.rect(screen,GRAY,(c*CELL,r*CELL,CELL,CELL),1)

    for v in visited:
        pygame.draw.rect(screen, LIGHT_BLUE, (v[1]*CELL,v[0]*CELL,CELL,CELL))
    for f in frontier:
        pygame.draw.rect(screen, YELLOW, (f[1]*CELL,f[0]*CELL,CELL,CELL))
    for p in path:
        pygame.draw.rect(screen, GREEN, (p[1]*CELL,p[0]*CELL,CELL,CELL))

    pygame.draw.rect(screen, BLUE, (0,0,CELL,CELL))
    pygame.draw.rect(screen, RED, ((COLS-1)*CELL,(ROWS-1)*CELL,CELL,CELL))

    text = font.render(
        f"{algo} | {heur} | Nodes: {nodes} | Cost: {cost} | Time: {exec_time:.2f} ms",
        True,(0,0,0)
    )
    screen.blit(text,(10,ROWS*CELL+20))
    pygame.display.flip()

def main():
    grid = [[1 if random.random()<DENSITY else 0 for _ in range(COLS)] for _ in range(ROWS)]
    grid[0][0] = 0
    grid[ROWS-1][COLS-1] = 0

    start = (0,0)
    goal = (ROWS-1,COLS-1)

    algo = "A*"
    heur = "Manhattan"

    openq = []
    g = {}
    parent = {}
    visited = set()
    frontier = set()
    path = []

    searching = False
    exec_time = 0

    running = True
    while running:
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    algo = "A*"
                if event.key == pygame.K_g:
                    algo = "GBFS"
                if event.key == pygame.K_m:
                    heur = "Manhattan"
                if event.key == pygame.K_e:
                    heur = "Euclidean"
                if event.key == pygame.K_r:
                    for r in range(ROWS):
                        for c in range(COLS):
                            grid[r][c] = 1 if random.random()<DENSITY else 0
                    grid[0][0] = 0
                    grid[ROWS-1][COLS-1] = 0

                if event.key == pygame.K_SPACE:
                    openq.clear()
                    visited.clear()
                    frontier.clear()
                    parent.clear()
                    path.clear()
                    g = {start:0}
                    h = manhattan if heur=="Manhattan" else euclidean
                    heapq.heappush(openq,(0,start))
                    frontier.add(start)
                    searching = True
                    t0 = time.perf_counter()

            if pygame.mouse.get_pressed()[0]:
                x,y = pygame.mouse.get_pos()
                if y < ROWS*CELL:
                    r,c = y//CELL,x//CELL
                    if (r,c) not in [start,goal]:
                        grid[r][c] = 1-grid[r][c]

        if searching and openq:
            _,cur = heapq.heappop(openq)
            frontier.discard(cur)
            visited.add(cur)

            if cur == goal:
                while cur in parent:
                    path.append(cur)
                    cur = parent[cur]
                path.reverse()
                exec_time = (time.perf_counter()-t0)*1000
                searching = False
            else:
                h = manhattan if heur=="Manhattan" else euclidean
                for n in neighbors(cur):
                    if grid[n[0]][n[1]]==1 or n in visited:
                        continue
                    cost = g[cur]+1
                    if n not in g or cost<g[n]:
                        g[n]=cost
                        parent[n]=cur
                        pr = h(n,goal) if algo=="GBFS" else cost+h(n,goal)
                        heapq.heappush(openq,(pr,n))
                        frontier.add(n)

        draw(grid,visited,frontier,path,algo,heur,len(visited),len(path),exec_time)

    pygame.quit()

main()