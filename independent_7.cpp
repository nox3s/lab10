#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#endif

std::vector<std::string> safeRead(const std::string& filename) {
    try {
        std::ifstream file(filename);
        if (!file.is_open()) {
            throw std::runtime_error("Файл не найден или нет прав на чтение.");
        }
        file.exceptions(std::ios::badbit);
        std::vector<std::string> lines;
        std::string line;
        while (std::getline(file, line)) {
            if (!line.empty() && line.back() == '\r') {
                line.pop_back();
            }
            lines.push_back(line);
        }
        if (!file.eof()) {
            throw std::runtime_error("Ошибка чтения файла.");
        }
        return lines;
    } catch (const std::exception& error) {
        std::cout << "Не удалось прочитать файл: " << error.what() << "\n";
        return {};
    }
}

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    std::string filename;
    if (argc > 1) {
        filename = argv[1];
    } else {
        std::cout << "Введите имя файла: ";
        std::getline(std::cin, filename);
    }
    for (const auto& line : safeRead(filename)) {
        std::cout << line << "\n";
    }
    return 0;
}