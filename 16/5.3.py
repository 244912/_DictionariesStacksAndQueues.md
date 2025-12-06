# Program tłumaczy słowa z angielskiego na polski korzystając ze słownika.

translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

word = input('Enter word to translate: ')

if word in translations:
    print(translations[word])
else:
    print('Translation is unavailable')