#include <string>
#include <cstring>

void unsafeCopy(char* dest, const char* src) {
    strcpy(dest, src);
}

int calculateDiscount(double price) {
    if (price > 1000) {
        return price * 0.15;
    } else if (price > 500) {
        return price * 0.10;
    } else {
        return price * 0.05;
    }
}

int processDataA(int value) {
    int result = value * 2;
    result += 10;
    result -= 5;
    return result;
}

int processDataB(int value) {
    int result = value * 2;
    result += 10;
    result -= 5;
    return result;
}

void longMethod() {
    int a = 1;
    int b = 2;
    int c = 3;
    for (int i = 0; i < 100; i++) {
        a += i;
        b += i * 2;
        c += i * 3;
    }
}
