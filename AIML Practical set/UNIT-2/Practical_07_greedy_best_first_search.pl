% Experiment 7: Implement Greedy Best-First Search using a heuristic function
% Save as greedy.pl
edge(a,b). edge(a,c). edge(b,d). edge(c,d). edge(d,g).
h(a,6). h(b,4). h(c,2). h(d,1). h(g,0).
greedy(Start, Goal, Path) :-
    greedy_loop([Start], Goal, [], Rev),
    reverse(Rev, Path).
greedy_loop([Goal|_], Goal, _, [Goal]).
greedy_loop([Node|Frontier], Goal, Visited, [Node|Path]) :-
    findall(H-Next,
        (edge(Node,Next), \+ member(Next,Visited),
         h(Next,H)),
        Pairs),
    keysort(Pairs, Sorted),
    pairs_values(Sorted, NextNodes),
    append(NextNodes, Frontier, NewFrontier),
    greedy_loop(NewFrontier, Goal, [Node|Visited], Path).
pairs_values([], []).
pairs_values([_-V|T], [V|R]) :- pairs_values(T,R).
?- greedy(a, g, P).
P = [a,c,d,g].
