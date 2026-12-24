% Experiment 9: Implement Hill Climbing for optimization problems
% Save as hill_climb.pl
% Maximize f(x) = -(x-5)^2 + 25
value(X, V) :- V is -((X-5)*(X-5)) + 25.
best_neighbor(X, Best) :-
    X1 is X-1, X2 is X+1,
    value(X,V), value(X1,V1), value(X2,V2),
    (V1 > V, V1 >= V2 -> Best = X1
    ; V2 > V -> Best = X2
    ; Best = X).
hill_climb(X, Optimum) :-
    best_neighbor(X, Next),
    (Next =:= X -> Optimum = X
    ; hill_climb(Next, Optimum)).
?- hill_climb(0, X).
X = 5.
