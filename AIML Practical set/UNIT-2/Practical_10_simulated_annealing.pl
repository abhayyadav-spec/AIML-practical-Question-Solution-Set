% Experiment 10: Solve an optimization problem using Simulated Annealing
% Experiment 10: Simulated Annealing in Prolog
% Maximize f(X) = -((X-5)*(X-5)) + 25
% This simple demonstration accepts improving moves and may accept
% a worse move according to the temperature.

:- use_module(library(random)).

value(X, V) :-
    V is -((X - 5) * (X - 5)) + 25.

anneal(Start, BestX, BestValue) :-
    value(Start, StartValue),
    anneal_steps(300, 20.0, 0.95, Start, StartValue,
                 Start, StartValue, BestX, BestValue).

anneal_steps(0, _, _, _, _, BestX, BestValue, BestX, BestValue) :- !.
anneal_steps(_, Temp, _, _, _, BestX, BestValue, BestX, BestValue) :-
    Temp < 0.001, !.
anneal_steps(Steps, Temp, Cooling, X, CurrentValue,
             BestX0, BestValue0, BestX, BestValue) :-
    random_between(-1, 1, Move),
    ( Move =:= 0 -> NextX is X + 1 ; NextX is X + Move ),
    value(NextX, NextValue),
    Delta is NextValue - CurrentValue,
    ( Delta >= 0 ->
        Accept = yes
    ;
        Probability is exp(Delta / Temp),
        random(R),
        ( R < Probability -> Accept = yes ; Accept = no )
    ),
    ( Accept = yes ->
        NewX = NextX, NewValue = NextValue
    ;
        NewX = X, NewValue = CurrentValue
    ),
    ( NewValue > BestValue0 ->
        NewBestX = NewX, NewBestValue = NewValue
    ;
        NewBestX = BestX0, NewBestValue = BestValue0
    ),
    NextTemp is Temp * Cooling,
    Remaining is Steps - 1,
    anneal_steps(Remaining, NextTemp, Cooling, NewX, NewValue,
                 NewBestX, NewBestValue, BestX, BestValue).

run :-
    anneal(0, X, V),
    format('Best x: ~w~nMaximum value: ~w~n', [X, V]).
