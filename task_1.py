str_time = '1h 45m,360s,25m,30m 120s,2h 60s'

t_minutes = 0

result = []

crashs = str_time.split(' ')
#print(crashs)

for crash in crashs:
    commas = crash.split(',')
    for comm in commas:
        result.append(comm)
#print(result)

for resul in result:
    if 'h' in resul:
        hours = int(resul.replace('h', ''))
        t_minutes += hours * 60
    elif 'm' in resul:
        minutes = int(resul.replace('m', ''))
        t_minutes += minutes
    elif 's' in resul:
        seconds = int(resul.replace('s', ''))
        t_minutes += seconds / 60
    else:
        continue
print(f'Общее время в минутах будет: {t_minutes} секунд.')

# ИИ использовался для вспоминания replace() и split()








