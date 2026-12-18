def escreva(*message):
    string = ' '.join(message)
    print ('~'*(len(string)+2))
    print(string.center(len(string)+2))
    print ('~'*(len(string)+2))

text = input('write a message: ')
escreva(text)