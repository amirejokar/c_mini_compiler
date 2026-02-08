// example3.c
// Demonstrating operator precedence

int main() {
    int result;
    
    // Expression: 2 + 3 * 4 - 10 / 2
    // Should parse as: 2 + (3 * 4) - (10 / 2)
    // Result: 2 + 12 - 5 = 9
    result = 2 + 3 * 4 - 10 / 2;
    
    return result;
}
