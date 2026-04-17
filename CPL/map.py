def find_path(graph, start, end, path=[]):
        path = path + [start]
        if start == end:
            return path
        if not start in graph:
            return None
        for node in graph[start]:
            if node not in path:
                newpath = find_path(graph, node, end, path)
                if newpath: return newpath
        return None

graph = {'Checkpoint_1': ['Checkpoint_2'],
             'Checkpoint_2': ['Checkpoint_1', 'Checkpoint_3'],
             'Checkpoint_3': ['Checkpoint_2','Checkpoint_4','Checkpoint_5'],
             'Checkpoint_4': ['Checkpoint_3'],
             'Checkpoint_5': ['Checkpoint_3']
             }

#checkpoint 1 -- third floor (staircase beginning)
#checkpoint 2 -- fourth floor (staircase end)
#checkpoint 3 -- fourth floor (intersection of the TL and IC corridor)
#checkpoint 4 -- fourth floor (TL)
#checkpoint 5 -- fourth floor (IC)
#                 ch.1
#                 ch.2
#                 ch.3
#              ch.4   ch.5

#def get_user(start,end):
  #functionalities

#get start and end node from voice recog.,buttons,etc.
#start_node = ''
#end_node = ''
path = find_path(graph, 'Checkpoint_4', 'Checkpoint_5')
print(path)
#for checkpoint in range(len(path)-1):
  #get_user(path[checkpoint],path[checkpoint+1]) 
  #consider return from the function as a success 