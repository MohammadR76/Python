import argparse
# create parser
parser = argparse.ArgumentParser()
parser.add_argument('my_arg', nargs='?', default='default_value', help='This is an optional positional argument')
args = parser.parse_args()
print(f"The value of my_arg is: {args.my_arg}")