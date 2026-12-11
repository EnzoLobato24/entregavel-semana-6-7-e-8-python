from abc import ABC, abstractmethod


class Cliente:
    def __init__(self, nome, email, cpf):
        self.nome = nome
        self.email = email
        self.cpf = cpf

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("Nome invalido")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if "@" not in valor or "." not in valor.split("@")[-1]:
            raise ValueError("E-mail invalido")
        self._email = valor

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, valor):
        valor = str(valor).replace(".", "").replace("-", "")
        if len(valor) != 11 or not valor.isdigit():
            raise ValueError("CPF invalido")
        self._cpf = valor

    def __str__(self):
        return f"{self.nome} ({self.email})"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, email={self.email!r}, cpf={self.cpf!r})"

    def __eq__(self, outro):
        if not isinstance(outro, Cliente):
            return NotImplemented
        return self.cpf == outro.cpf


class Conta(ABC):
    def __init__(self, numero, titular, saldo=0.0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("Numero da conta deve ser um inteiro positivo")
        self._numero = valor

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise TypeError("Titular deve ser um Cliente")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("Saldo deve ser numerico")
        if valor < 0:
            raise ValueError("Saldo nao pode ser negativo")
        self._saldo = float(valor)

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Valor de deposito deve ser positivo")
        self.saldo += valor

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("Valor de saque deve ser positivo")
        if valor > self.saldo:
            raise ValueError("Saldo insuficinte")
        self.saldo -= valor

    @abstractmethod
    def atualizacao_mensal(self):
        pass

    @abstractmethod
    def tipo(self):
        pass

    def __str__(self):
        return f"{self.tipo()} n {self.numero} | Titular: {self.titular.nome} | Saldo: R$ {self.saldo:.2f}"

    def __repr__(self):
        return f"{self.__class__.__name__}(numero={self.numero}, titular={self.titular.nome!r}, saldo={self.saldo})"

    def __eq__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.numero == outra.numero

    def __lt__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.saldo < outra.saldo


class ContaCorrente(Conta):
    def __init__(self, numero, titular, saldo=0.0, taxa_manutencao=15.0, tarifa_saque=2.0):
        super().__init__(numero, titular, saldo)
        self.taxa_manutencao = taxa_manutencao
        self.tarifa_saque = tarifa_saque

    @property
    def taxa_manutencao(self):
        return self._taxa_manutencao

    @taxa_manutencao.setter
    def taxa_manutencao(self, valor):
        if valor < 0:
            raise ValueError("Taxa de manutencao nao pode ser negativa")
        self._taxa_manutencao = valor

    @property
    def tarifa_saque(self):
        return self._tarifa_saque

    @tarifa_saque.setter
    def tarifa_saque(self, valor):
        if valor < 0:
            raise ValueError("Tarifa de saque nao pode ser negativa")
        self._tarifa_saque = valor

    def sacar(self, valor):
        super().sacar(valor)
        self.saldo -= self.tarifa_saque

    def atualizacao_mensal(self):
        self.saldo = max(self.saldo - self.taxa_manutencao, 0)

    def tipo(self):
        return "Conta Corrente"

    def __str__(self):
        return super().__str__() + f" | Taxa mensal: R$ {self.taxa_manutencao:.2f}"


class ContaPoupanca(Conta):
    def __init__(self, numero, titular, saldo=0.0, taxa_rendimento=0.005):
        super().__init__(numero, titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self):
        return self._taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor):
        if not 0 <= valor <= 0.05:
            raise ValueError("Taxa de rendimento deve estar entre 0 e 5%")
        self._taxa_rendimento = valor

    def atualizacao_mensal(self):
        self.saldo += self.saldo * self.taxa_rendimento

    def tipo(self):
        return "Conta Poupanca"

    def __str__(self):
        return super().__str__() + f" | Rendimento: {self.taxa_rendimento * 100:.1f}% a.m."


def main():
    ana = Cliente("Ana Souza", "ana@email.com", "123.456.789-00")
    bruno = Cliente("Bruno Lima", "bruno@email.com", "98765432100")
    carla = Cliente("Carla Mendes", "carla@email.com", "11122233344")

    contas = [
        ContaCorrente(1001, ana, 1500),
        ContaPoupanca(2001, ana, 3000),
        ContaCorrente(1002, bruno, 250, taxa_manutencao=10),
        ContaPoupanca(2002, bruno, 800, taxa_rendimento=0.007),
        ContaCorrente(1003, carla, 50),
        ContaPoupanca(2003, carla, 12000),
        ContaCorrente(1004, carla, 700, tarifa_saque=0),
    ]

    print("=== Clientes ===")
    for cliente in (ana, bruno, carla):
        print(cliente)

    print("\n=== Contas ===")
    for conta in contas:
        print(conta)

    print("\n=== Polimorfismo: atualizacao mensal ===")
    for conta in contas:
        antes = conta.saldo
        conta.atualizacao_mensal()
        print(f"{conta.tipo()} {conta.numero}: R$ {antes:.2f} -> R$ {conta.saldo:.2f}")

    print("\n=== Operacoes ===")
    contas[0].depositar(200)
    contas[0].sacar(100)
    print("Deposito e saque relizados:", contas[0])

    print("\n=== Tratamento de erros ===")
    testes = [
        lambda: Cliente("X", "x@email.com", "12345678900"),
        lambda: Cliente("Diego Rocha", "diego.email.com", "12345678900"),
        lambda: Cliente("Diego Rocha", "diego@email.com", "123"),
        lambda: ContaCorrente(-5, ana),
        lambda: ContaPoupanca(2004, "Ana", 100),
        lambda: ContaPoupanca(2005, bruno, -50),
        lambda: ContaPoupanca(2006, bruno, 100, taxa_rendimento=0.2),
        lambda: contas[1].depositar(-10),
        lambda: contas[4].sacar(5000),
        lambda: contas[4].sacar(contas[4].saldo),
    ]
    for teste in testes:
        try:
            teste()
            print("Operacao realizada sem erro")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")

    print("\n=== Metodos especiais ===")
    print(repr(ana))
    print(repr(contas[1]))
    numeroConta = ContaCorrente(1001, bruno)
    print("contas[0] == conta 1001 de outro titular?", contas[0] == numeroConta)
    print("Ana == Bruno?", ana == bruno)
    print("contas[2] < contas[5]?", contas[2] < contas[5])

    print("\n=== Contas ordenadas por saldo ===")
    for conta in sorted(contas):
        print(conta)

    try:
        Conta(9999, ana)
    except TypeError as erro:
        print(f"\nNao e possivel instanciar Conta: {erro}")


if __name__ == "__main__":
    main()
