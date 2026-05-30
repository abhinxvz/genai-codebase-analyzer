#include <iostream>
#include <string>

class Calculator {
private:
    double result;
    
public:
    Calculator() : result(0.0) {}
    
    double add(double a, double b) {
        result = a + b;
        return result;
    }
    
    double subtract(double a, double b) {
        result = a - b;
        return result;
    }
    
    double multiply(double a, double b) {
        result = a * b;
        return result;
    }
    
    double divide(double a, double b) {
        result = a / b;
        return result;
    }
    
    double getResult() {
        return result;
    }
};

int complexFunction(int x) {
    int result = 0;
    
    if (x > 0) {
        if (x > 10) {
            if (x > 20) {
                result = x * 3;
            } else {
                result = x * 2;
            }
        } else {
            result = x;
        }
    } else if (x < 0) {
        if (x < -10) {
            result = x / 2;
        } else {
            result = x;
        }
    } else {
        result = 0;
    }
    
    return result;
}

int main() {
    Calculator calc;
    
    std::cout << "5 + 3 = " << calc.add(5, 3) << std::endl;
    std::cout << "10 - 4 = " << calc.subtract(10, 4) << std::endl;
    std::cout << "6 * 7 = " << calc.multiply(6, 7) << std::endl;
    std::cout << "20 / 4 = " << calc.divide(20, 4) << std::endl;
    
    return 0;
}
