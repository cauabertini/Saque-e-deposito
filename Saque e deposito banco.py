saldo = 0
print('R$', saldo)

deposito = float(input('Digite a quantidade de dinheiro desejada a ser depositada: R$ '))
saldo += deposito
print('R$', saldo)

operacao_bancaria = input('Você deseja realizar um saque? s/n: ').lower()

while operacao_bancaria == 's':
    saque = float(input('Digite a quantidade de dinheiro desejada a ser sacada: R$ '))

    if saque <= saldo:
        saldo -= saque
        print('Saque realizado')
        print(f'Saldo atual: R$ {saldo}')
    else:
        print('Saldo insuficiente')

    operacao_bancaria = input('Deseja realizar outro saque? s/n: ').lower()

print('Operação encerrada.')