import requests

print('\n>> Welcome to the Python Dictionary. Type "q" to quit. <<\n')

while True:
    user_input = input('Enter a word:\n>> ').strip()

    if user_input.lower() == 'q':
        print('See you next time, in search of meaning.')
        break

    url = f'https://api.dictionaryapi.dev/api/v2/entries/en/{user_input}'
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(f'\nDefinitions for \'{user_input}\':\n')

        for meaning in data[0]['meanings']:
            part_of_speech = meaning.get('partOfSpeech', 'unknown')
            print(f'Part of speech: {part_of_speech}')

            for index, definition in enumerate(meaning['definitions'], start=1):
                print(f'  {index}. {definition["definition"]}')

                if 'example' in definition:
                    print(f'     Example: {definition["example"]}')
            print()
    else:
        print('Word not found.')
    print('-' * 40)
