% Experiment 12: Solve the N-Queens problem using backtracking to satisfy CSP constraints
% Save as nqueens.pl
n_queens(N, Solution) :-
    numlist(1, N, Rows),
    permutation(Rows, Solution),
    safe(Solution).
safe([]).
safe([Q|Rest]) :-
    safe_from(Q, Rest, 1),
    safe(Rest).
safe_from(_, [], _).
safe_from(Q, [R|Rest], D) :-
    abs(Q-R) =\= D,
    D1 is D+1,
    safe_from(Q, Rest, D1).
?- n_queens(4, S).
S = [2,4,1,3] ;
S = [3,1,4,2].
