types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def create_tickets_by_type(typ, tick):
    result = {}
    processed_tickets = []

    for key, values in typ.items():
        current_tickets = tick[key]
        unique_tickets = []
        for ticket in current_tickets:

            if ticket not in unique_tickets and ticket not in processed_tickets:
                unique_tickets.append(ticket)
                processed_tickets.append(ticket)
        result[values] = unique_tickets
    return result

tickets_by_type = create_tickets_by_type(types, tickets)
print(f'tickets_by_type = {tickets_by_type}')

## Обращалась к ИИ за некоторыми разъяснениями и уточнениями
