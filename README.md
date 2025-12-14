# Bellman–Ford experiments 

##Project structure
"graph.py" граф (adj list + adj matrix), конвертери
"generator.py" Ердеша-Реньї генератор: n, δ, ваги (можливі від’ємні)
"bellman_ford.py" алгоритм та знаходження від’ємних циклів
"experiments.py" запуск серій експериментів, збереження CSV
"plot.py" побудова графіків з CSV
"plot_list_vs_matrix.py" Створення bar chart-ів з CSV для порівняння часу роботи алгоритму на різних поданнях графа  

##How to run
python experiments.py
Параметри всередині файлу: списки "ns", "densities", "runs_per_point"
Результат: "results.csv" з колонками "n, density, rep, time_list_ms, ..."

##Plotting
python plot.py
Читає "results.csv", будує "plot.png" (час vs n для різних δ)

##Notes
Алгоритм працює з від’ємними вагами; у разі від’ємного циклу виставляється прапорець
Генерація графа не входить у таймінг алгоритму (винесено за вимір)
Для серії "matrix" рахуйте окремо час конвертації (за потреби)

##AI usage
Використано ШІ для допомоги з каркасом коду/графіків. Текст звіту написано вручну