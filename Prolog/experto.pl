% ============================================
% SISTEMA EXPERTO - Diagnóstico de Enfermedades
% ============================================

% Síntomas por enfermedad
sintoma(gripa, fiebre).
sintoma(gripa, tos).
sintoma(gripa, congestion_nasal).
sintoma(gripa, dolor_cuerpo).

sintoma(covid, fiebre).
sintoma(covid, tos).
sintoma(covid, perdida_olfato).
sintoma(covid, dificultad_respirar).

sintoma(alergia, congestion_nasal).
sintoma(alergia, estornudos).
sintoma(alergia, ojos_llorosos).

sintoma(gastritis, dolor_estomago).
sintoma(gastritis, nauseas).
sintoma(gastritis, acidez).

% Tratamientos
tratamiento(gripa, 'Reposo, líquidos y paracetamol').
tratamiento(covid, 'Aislamiento, médico y oxímetro').
tratamiento(alergia, 'Antihistamínico y evitar alérgenos').
tratamiento(gastritis, 'Antiácidos, dieta blanda y reposo').

% Regla de diagnóstico
diagnostico(Enfermedad, Sintomas) :-
    findall(S, sintoma(Enfermedad, S), TodosSintomas),
    intersection(Sintomas, TodosSintomas, Coincidencias),
    length(Coincidencias, N),
    N >= 2.