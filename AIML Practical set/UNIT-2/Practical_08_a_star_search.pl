% Experiment 8: Implement the A* Search algorithm to find the optimal path
% Python-style pseudocode is not used here; this Prolog program uses a simple
% priority-list implementation. Save as astar.pl
edge(a,b,2). edge(a,c,4). edge(b,d,3). edge(c,d,1). edge(d,g,2).
heuristic(a,5). heuristic(b,4). heuristic(c,3). heuristic(d,2). heuristic(g,0).
astar(Start, Goal, Path, Cost) :-
    heuristic(Start,H),
    astar_open([H-0-[Start]], Goal, [], RevPath, Cost),
    reverse(RevPath, Path).
astar_open([_-Cost-[Goal|Rest]|_], Goal, _, [Goal|Rest], Cost).
astar_open([_-G-[Node|Rest]|Open], Goal, Closed, Path, Cost) :-
    findall(F-NewG-[Next,Node|Rest],
      (edge(Node,Next,W), \+ member(Next,Closed),
       NewG is G+W, heuristic(Next,H), F is NewG+H),
      Children),
    append(Open,Children,All), keysort(All,Sorted),
    astar_open(Sorted,Goal,[Node|Closed],Path,Cost).
?- astar(a, g, P, C).
P = [a,b,d,g], C = 7.
