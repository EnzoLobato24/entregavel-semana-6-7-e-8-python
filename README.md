# Sistema Bancário

## Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        nome
        email
        cpf
    }

    class Conta {
        <<abstract>>
        numero
        titular
        saldo
        depositar(valor)
        sacar(valor)
        atualizacao_mensal()
        tipo()
    }

    class ContaCorrente {
        taxa_manutencao
        tarifa_saque
        sacar(valor)
        atualizacao_mensal()
        tipo()
    }

    class ContaPoupanca {
        taxa_rendimento
        atualizacao_mensal()
        tipo()
    }

    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Conta --> Cliente : titular
```

## Decisões de modelagem

Usei herança entre `Conta`, `ContaCorrente` e `ContaPoupanca` porque uma conta corrente é uma conta, e uma poupança também. As duas têm número, titular e saldo, e as duas fazem depósito e saque. Por isso essa parte fica na classe `Conta`, e as filhas só chamam `super().__init__()` e acrescentam o que é delas.

`Conta` é abstrata porque não faz sentido existir uma conta que não seja de nenhum tipo. Os métodos `atualizacao_mensal()` e `tipo()` ficaram abstratos, e cada filha implementa do seu jeito: a corrente desconta a taxa de manutenção e a poupança aplica o rendimento do mês.

Já entre conta e cliente usei composição. Uma conta não é um cliente, ela tem um titular. Então o cliente entra como atributo da conta, e um mesmo cliente pode ter mais de uma conta.

## Exemplos de uso

```python
ana = Cliente("Ana Souza", "ana@email.com", "123.456.789-00")

corrente = ContaCorrente(1001, ana, 1500)
poupanca = ContaPoupanca(2001, ana, 3000)

corrente.depositar(200)
corrente.sacar(100)

for conta in [corrente, poupanca]:
    conta.atualizacao_mensal()
    print(conta)
```

Saída:

```
Conta Corrente n 1001 | Titular: Ana Souza | Saldo: R$ 1583.00 | Taxa mensal: R$ 15.00
Conta Poupanca n 2001 | Titular: Ana Souza | Saldo: R$ 3015.00 | Rendimento: 0.5% a.m.
```

Tentando criar um objeto inválido:

```python
try:
    ContaPoupanca(2002, ana, -50)
except ValueError as erro:
    print(erro)
```

```
Saldo nao pode ser negativo
```

## Validações com @property

Os atributos são validados nos setters, e o `__init__` já passa por eles. Assim o objeto não chega a ser criado se algum dado estiver errado.

- `nome`: precisa ter pelo menos 2 caracteres.
- `email`: precisa ter `@` e um ponto depois dele.
- `cpf`: precisa ter 11 números. Pontos e traço são aceitos e removidos.
- `numero`: tem que ser um inteiro positivo.
- `titular`: tem que ser um objeto `Cliente`.
- `saldo`: tem que ser um número e nunca pode ficar negativo, nem na criação nem depois de um saque.
- `taxa_manutencao` e `tarifa_saque`: não podem ser negativas.
- `taxa_rendimento`: tem que estar entre 0 e 5% ao mês.

Se alguma regra não for respeitada é lançado um `ValueError` (ou `TypeError`, no caso do titular e do saldo não numérico).
