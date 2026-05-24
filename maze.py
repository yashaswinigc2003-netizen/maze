from pyamaze import maze, agent
from queue import PriorityQueue


def h(cell1, cell2):
    x1, y1 = cell1
    x2, y2 = cell2
    return abs(x1 - x2) + abs(y1 - y2)



def aStar(m):

    start = (m.rows, m.cols)
    goal = (1, 1)

    g_score = {cell: float('inf') for cell in m.grid}
    g_score[start] = 0

    f_score = {cell: float('inf') for cell in m.grid}
    f_score[start] = h(start, goal)

    open = PriorityQueue()
    open.put((f_score[start], start))

    came_from = {}

    while not open.empty():

        currCell = open.get()[1]

        if currCell == goal:
            break

        for d in 'ESNW':

            if m.maze_map[currCell][d]:

                if d == 'E':
                    child = (currCell[0], currCell[1] + 1)
                elif d == 'W':
                    child = (currCell[0], currCell[1] - 1)
                elif d == 'N':
                    child = (currCell[0] - 1, currCell[1])
                elif d == 'S':
                    child = (currCell[0] + 1, currCell[1])

                temp_g = g_score[currCell] + 1
                temp_f = temp_g + h(child, goal)

                if temp_f < f_score[child]:

                    g_score[child] = temp_g
                    f_score[child] = temp_f

                    open.put((temp_f, child))
                    came_from[child] = currCell

    
    fwdpath = {}
    cell = goal   

    while cell != start:
        prev = came_from[cell]
        fwdpath[prev] = cell
        cell = prev

    return fwdpath



if __name__ == '__main__':
    m = maze(5, 5)
    m.CreateMaze()

    path = aStar(m)

    a = agent(m, footprints=True)

    m.tracePath({a: path})

m.run()



