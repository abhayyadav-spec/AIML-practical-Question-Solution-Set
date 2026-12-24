% Experiment 6: Implement Breadth-First Search (BFS) to find the shortest path in a graph
% Save as bfs.pl
edge(a,b). edge(a,c). edge(b,d). edge(c,e).
edge(d,f). edge(e,f). edge(b,e).
connected(X,Y) :- edge(X,Y).
connected(X,Y) :- edge(Y,X).
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).
bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([Path|Queue], Goal, Result) :-
    Path = [Node|_],
    findall([Next|Path],
        (connected(Node, Next), \+ member(Next, Path)),
        NewPaths),
    append(Queue, NewPaths, Updated),
    bfs_queue(Updated, Goal, Result).
?- bfs(a, f, P).
P = [a,b,d,f].
