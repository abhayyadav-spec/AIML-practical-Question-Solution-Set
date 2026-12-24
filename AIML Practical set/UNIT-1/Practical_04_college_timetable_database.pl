% Experiment 4: Develop a timetable database and answer queries regarding faculty, subjects and classrooms
% Save as timetable.pl
% timetable(Day, Time, Subject, Faculty, Room).
timetable(mon, '09:00', ai, dr_sharma, r101).
timetable(mon, '10:00', java, mr_verma, lab1).
timetable(tue, '09:00', dbms, ms_gupta, r202).
timetable(wed, '11:00', ai, dr_sharma, r101).
timetable(thu, '12:00', maths, mr_singh, r105).
faculty_class(F, D, T, S, R) :-
    timetable(D, T, S, F, R).
room_class(Room, D, T, S, F) :-
    timetable(D, T, S, F, Room).
subject_class(Sub, D, T, F, R) :-
    timetable(D, T, Sub, F, R).
?- faculty_class(dr_sharma, D, T, S, R).
D = mon, T = '09:00', S = ai, R = r101 ;
D = wed, T = '11:00', S = ai, R = r101.
?- room_class(lab1, D, T, S, F).
D = mon, T = '10:00', S = java, F = mr_verma.
