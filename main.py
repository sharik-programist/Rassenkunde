import defs

work = True
print('Привет, эта программа поможет узнать вам, какое место вы занимаете в расовой иерархии Третьего Райха (1933-1945), судя из расового учения «Rassenkunde», основанным антропологом Эгоном фон Эйкштедтом.')

while work:
user_input = int(input('Чтобы начать, введите 1 (или 0 для выхода): '))
if user_input == 0:
work = False
elif user_input == 1:
print(f'Выберите пункт:\n1. Антропометрическая анкета\n2.Расовая карта\n')
user_choice = int(input())
if user_choice == 1:
defs.antropometric_anket()
elif user_choice == 2:
print('y') # сюда импорт функций Расовой карты
else:
print('Ошибка')
else:
print('Ошибка')
