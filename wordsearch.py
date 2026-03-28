import argparse

def read_wordlist(filename):
    with open(filename, 'r') as file:
        list = [line.strip() for line in file]
    return list

def read_matrix(filename):
    with open(filename, 'r') as file:
        matrix = [line.strip().split(',') for line in file]
    return matrix

def find_words(word_list, matrix, directions):
    outputs_dict = {}
    directions_list = direction_split(directions)
    for direction in directions_list:
        for word, count in direction_operator(direction, matrix, word_list):
            if word in outputs_dict:
                outputs_dict[word] += count
            else:
                outputs_dict[word] = count

    outputs_list = [(word, count) for word, count in outputs_dict.items()]
    return outputs_list

def direction_split(directions):
    lst = []
    for char in directions:
        if char not in lst:
            lst.append(char)
    return lst

def word_split(word):
    lst = [char for char in word]
    return lst

def direction_operator(direction, matrix, word_list):
    output = []

    if direction == 'u':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row - i < 0:
                                break
                            if word_letter_list[i] == matrix[row - i][column]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'd':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row + i >= len(matrix):
                                break
                            if word_letter_list[i] == matrix[row + i][column]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'l':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if column - i < 0:
                                break
                            if word_letter_list[i] == matrix[row][column - i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'r':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if column + i >= len(matrix[0]):
                                break
                            if word_letter_list[i] == matrix[row][column + i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'w':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row - i < 0 or column + i >= len(matrix[0]):
                                break
                            if word_letter_list[i] == matrix[row - i][column + i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'x':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row - i < 0 or column - i < 0:
                                break
                            if word_letter_list[i] == matrix[row - i][column - i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'y':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row + i >= len(matrix) or column + i >= len(matrix[0]):
                                break
                            if word_letter_list[i] == matrix[row + i][column + i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    elif direction == 'z':
        for word in word_list:
            appearance_counter = 0
            word_letter_list = word_split(word)
            for row in range(len(matrix)):
                for column in range(len(matrix[0])):
                    if matrix[row][column] == word_letter_list[0]:
                        letter_counter = 0
                        for i in range(len(word_letter_list)):
                            if row + i >= len(matrix) or column - i < 0:
                                break
                            if word_letter_list[i] == matrix[row + i][column - i]:
                                letter_counter += 1
                        if letter_counter == len(word_letter_list):
                            appearance_counter += 1
        
            if appearance_counter > 0:
                output.append((word, appearance_counter))

    return output

def write_output(results, filename):
    with open(filename, 'w') as file:
        for word, count in results:
            file.write(f"{word},{count}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search for words in a matrix.")
    parser.add_argument("word_file", help="The name of the word file.")
    parser.add_argument("matrix_file", help="The name of the input file containing the matrix.")
    parser.add_argument("output_file", help="The name of the output file where results will be written.")
    parser.add_argument("directions", help="A sequence of letters containing search directions.")
    
    args = parser.parse_args()
    
    word_list = read_wordlist(args.word_file)
    matrix = read_matrix(args.matrix_file)
    results = find_words(word_list, matrix, args.directions)
    write_output(results, args.output_file)

    
