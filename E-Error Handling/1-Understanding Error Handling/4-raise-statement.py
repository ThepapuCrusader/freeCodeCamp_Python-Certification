# el objetivo de raise manualmente lanzar excepciones

def edad(age):
    if age < 0:
        raise ValueError('La edad no puede ser un valor negativo') # raise acttiva la excepcion
        return age

try:
    edad(-2)
except ValueError as e:
    print(f'Error: {e}')


# raise tambien puede ser usao para re-lanzar una excepcion, para registrar o informacion o hacer una limpieza
def process_data(data):
    try:
        result = int(data)
        return result * 2
    except ValueError:
        print('Logging: Invalid data received')
        raise  # re-lanzar una excepcion requiere que raise no tenga argumentos

try:
    process_data('abc')
except ValueError:
    print('Handled at higher level')


# tambien puedes crear tus propias excepciones 
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f'Insufficient funds: ${balance} available, ${amount} requested')

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(100, 150)
except InsufficientFundsError as e:
    print(f'Transaction failed: {e}')


# otro de los usos de raise es al combinarlo con 'from' para vincular excepciones, mostrando asi las relaciones entre varios excepciones
def parse_config(filename):
    try:
        with open(filename, 'r') as file:
            data = file.read()
            return int(data)
    except FileNotFoundError:
        raise ValueError('Configuration file is missing') from None
    except ValueError as e:
        raise ValueError('Invalid configuration format') from e

config = parse_config('config.txt')