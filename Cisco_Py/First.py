# First task: Print function
print("Hello, World!")
print("My name is Alausa Fatiha.")

# What happens when a print fuction isn't defined? Will it throw an error or print nothing?
print("The itsy bitsy spider climbed up the waterspout.")
print() # Nothing was printed because the print function was called without any arguments. You can either add or ommit the quotes in the parentheses, it prints either way.
print("Down came the rain and washed the spider out.")

# The \n character is used to create a new line in the output. It can be used within a string to break the text into multiple lines.
print("The itsy bitsy spider \n climbed up the waterspout.")
print()
print("Down came the rain\nand washed the spider out.")

# What happens when a print fuction has multiple arguments? It prints all the arguments separated by a space. You can also use the sep parameter to specify a different separator.
print("The itsy bitsy spider","climbed up" , "the waterspout.")

# KEYWORD ARGUMENTS: Should always be placed after positional arguments. They are used to specify the value of a parameter in a function call. In the print function, the sep and end parameters are keyword arguments that can be used to customize the output.

print("My name is", "Python.", end=" ") #end parameter is used to specify what to print at the end of the output. By default, it is used to define a new line '\n', best to include it for double line breaks because by default py moves to a new line after a print function. However, if it's argument is specified (space, comma, etc.), it prints after the current line of print argument, followed by the next line's print argument, on the same line.
print("Monty Python.")
print("My name is", "Python.", end="\n\n")

print("My", "name", "is", "Monty", "Python.", sep="-") #sep parameter is used to specify what to print between the arguments. By default, it is a space, however, if it's argument is specified (space, comma, etc.), it prints between the arguments.

# Both end and sep parameters can be used together in a print function to customize the output. The end parameter is used to specify what to print at the end of the output, while the sep parameter is used to specify what to print between the arguments.
print("My", "name", "is", sep="_", end="*")
print("Monty", "Python.", sep="*", end="*\n") #The \n char after the '*' is used to create a new line in the output. Without it, the next print function will be printed on the same line as the previous one.
print("Get it")

##########Play Ground:##############
print("Programming","Essentials","in", sep="***", end="...")
print("Python") #Expected Result: Programming***Essentials***in...Python Result: Programming***Essentials***in...Python

########## Scenario ###############
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")

# minimize the number of print() function invocations by inserting the \n sequence into the strings;
# make the arrow twice as large (but keep the proportions)
# duplicate the arrow, placing both arrows side by side; note: a string may be multiplied by using the following trick: "string" * 2 will produce "stringstring" (we'll tell you more about it soon)
# remove any of the quotes, and look carefully at Python's response; pay attention to where Python sees an error ‒ is this the place where the error really exists?
# do the same with some of the parentheses;
# change any of the print words into something else, differing only in case (e.g., Print) ‒ what happens now?
# replace some of the quotes with apostrophes; watch what happens carefully.
###############################################
############## Solution ##############
###################
print("original version:")
###################
print('    *') # NB: the wrapping quotes can either be single or double quotes, but they must match.
print("   * *")
print("  *   *")
print(' *     *')
print('***   ***')
print('  *   *')
print("  *   *")
print("  *****")
###################
print("with fewer 'print()' invocations:") # The use of the \n character allows for fewer print() invocations, as it creates a new line in the output without needing to call print() again.
###################
print("    *\n   * *\n  *   *\n *     *\n***   ***")
print("  *   *\n  *   *\n  *****")
###################
print("higher:") # The arrow is twice as large, but the proportions are kept the same.
###################
print("        *")
print("       * *")
print("      *   *")
print("     *     *")
print("    *       *")
print("   *         *")
print("  *           *")
print(" *             *")
print("******     ******")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *     *")
print("     *******")
###################
print("doubled:") # The arrow is duplicated, placing both arrows side by side. The string multiplication trick is used to achieve this. {"string" * 2 will produce "stringstring"}. The number used
###################
print("        *        "*2)
print("       * *       "*2)
print("      *   *      "*2)
print("     *     *     "*2)
print("    *       *    "*2)
print("   *         *   "*2)
print("  *           *  "*2)
print(" *             * "*2)
print("******     ******"*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *     *     "*2)
print("     *******     "*2)

#Literals
print("Literals are the raw data given in a variable or constant. They can be of different types such as string, integer, float, boolean, etc. For example, 'Hello' is a string literal, 42 is an integer literal, and 3.14 is a float literal.")
print(6.65672*10**-34) #Expected Result: 6.65672e-34 Result: 6.65672e-34
print(True > False) #Expected Result: True Result: True
print (True < False) #Expected Result: False Result: False

#Python as a calculator
print("Python can be used as a calculator to perform basic arithmetic operations such as addition, subtraction, multiplication, and division. It can also handle more complex mathematical functions such as exponentiation, square roots, and logarithms.")
print(2 + 3) #Expected Result: 5 Result: 5
print(5 - 2) #Expected Result: 3 Result: 3 (Binary way of subtraction, requires a left and right operand, the left operand is subtracted from the right operand.)
print(-1.1) #Expected Result: -1.1 Result: -1.1 (Unary way of subtraction, requires only one operand, the operand is negated.)
print(4 * 3) #Expected Result: 12 Result: 12
print(10 / 2) #Expected Result: 5.0 Result: 5.0 (Note: Division in Python 3 always returns a float, even if the result is a whole number.)
print(10 // 2) #Expected Result: 5 Result: 5 (Note: The // operator performs floor division, which returns the largest integer less than or equal to the result. It escapes the float result of division by returning an integer result if the result is a whole number.)
print(10 // 3.) #Expected Result: 3.0 Result: 3.0 (In this case of one operands being a float, it rounds the result down to zero decimal places and returns a float result.)
print(6 // -4) #Expected Result: -2 Result: -2 (In this case of one operans being a negative number, it rounds the result down to the next lowest integer and returns an integer result.)
print(6 // -4.) #Expected Result: -2.0 Result: -2.0 (In this case of one operands being a negative number and the other being a float, it rounds the result down to the next lowest integer and returns a float result.)
print(2 ** 3) #Expected Result: 8 Result: 8 (Exponentiation) (It escapes the float result of divison by returning an integer result if the result is a whole number.)
print(2 ** 3.) #Expected Result: 8.0 Result: 8.0 (Exponentiation) (It returns a float result if any of the operands is a float.)