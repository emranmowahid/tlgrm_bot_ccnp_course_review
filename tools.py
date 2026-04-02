from telegram import InlineKeyboardButton

from database import fetch_not_read


def generate_keyboard(num_rows=3):
    '''take all data from database, separate values
    id, name [[1, vlan], [2, stp]] '''
    result = fetch_not_read()
    final_list = []
    for each in result:
        new_list = [each[0], each[1]]
        final_list.append(new_list)

    ''' generate inline keyboard with [id and vlan], [id and stp]'''
    final = []
    first = []
    i = 0
    for section in final_list:
        if i == num_rows:
            final.append(first)
            first = []
            i = 0
        first.append(InlineKeyboardButton(section[1], callback_data=section[0]))
        i += 1
    if first:
        final.append(first)
    return final


