#include <fstream>
#include <iomanip>
#include <iostream>
#include <regex>
#include <string>
#include <utility>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#endif

std::string trim(const std::string& value) {
    auto first = value.find_first_not_of(" \t\r\n");
    if (first == std::string::npos) {
        return "";
    }
    auto last = value.find_last_not_of(" \t\r\n");
    return value.substr(first, last - first + 1);
}

// Цена хранится в копейках, чтобы исключить ошибки округления.
long long toKopecks(const std::string& price) {
    auto dot = price.find('.');
    long long rubles = std::stoll(price.substr(0, dot));
    std::string fraction = dot == std::string::npos ? "" : price.substr(dot + 1);
    while (fraction.size() < 2) {
        fraction += '0';
    }
    return rubles * 100 + std::stoll(fraction);
}

void printPrice(long long kopecks) {
    std::cout << kopecks / 100 << '.'
              << std::setw(2) << std::setfill('0') << kopecks % 100 //из 105 копеек получим вывод 1,05 р
              << std::setfill(' ') << " руб.\n";
}

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    std::string filename = argc > 1 ? argv[1] : "data/purchases.txt";
    std::ifstream file(filename);
    if (!file.is_open()) {
        std::cout << "Файл покупок не найден!\n";
        return 1;
    }

    std::regex pricePattern(R"([0-9]{1,9}(\.[0-9]{1,2})?)");
    std::string line;
    int number = 0; //счетчик строк
    long long total = 0;
    std::vector<std::pair<std::string, long long>> expensive; //для хранения покупок дороже 1000р

    while (std::getline(file, line)) {
        ++number; 
        auto separator = line.find(';');
        if (separator == std::string::npos ||
            line.find(';', separator + 1) != std::string::npos) {
            std::cout << "Строка " << number << ": неверный формат.\n";
            continue;
        }
        std::string name = trim(line.substr(0, separator));
        std::string price = trim(line.substr(separator + 1));
        if (name.empty() || !std::regex_match(price, pricePattern)) {
            std::cout << "Строка " << number << ": неверный формат.\n";
            continue;
        }

        long long amount = toKopecks(price);
        total += amount;
        if (amount > 100000) {
            expensive.push_back({name, amount});
        }
    }

    if (file.bad()) {
        std::cout << "Ошибка чтения файла.\n";
        return 1;
    }
    std::cout << "Общая стоимость: ";
    printPrice(total);
    std::cout << "Покупки дороже 1000 рублей:\n";
    if (expensive.empty()) {
        std::cout << "Нет таких покупок.\n";
    }
    for (const auto& purchase : expensive) {
        std::cout << purchase.first << ": ";
        printPrice(purchase.second);
    }
    return 0;
}
