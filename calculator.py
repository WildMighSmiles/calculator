import operator as op
from functools import reduce

user_input = input()
tokens = user_input.split()
assert(len(tokens) == 3)

operator = tokens[1]
args = map(int, [tokens[0], tokens[2]])

reducers = {
	'+': op.add,
	'-': op.sub,
	'*': op.mul,
	'/': op.truediv
}

assert(operator in reducers)
result = reduce(reducers[operator], args)

print("{} = {}".format(user_input, result))
