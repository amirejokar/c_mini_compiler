// example2.c
// Complex example with control flow

int factorial(int n) {
    int result;
    result = 1;
    
    while (n) {
        result = result * n;
        n = n - 1;
    }
    
    return result;
}

int main() {
    int x;
    int y;
    
    x = 5;
    
    if (x) {
        y = x * 2 + 10;
    } else {
        y = 0;
    }
    
    return y;
}
