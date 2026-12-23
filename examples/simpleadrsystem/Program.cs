using System;
using System.IO;

namespace SimpleADRSystem
{
    class Program
    {
        static void Main(string[] args)
        {
            // Путь к директории с ADR файлами
            string adrDirectory = "adr";

            // Проверяем наличие директории
            if (!Directory.Exists(adrDirectory))
            {
                Console.WriteLine("Директория ADR не найдена. Создаем...");
                Directory.CreateDirectory(adrDirectory);
            }

            // Пример создания нового ADR файла
            string newAdrFile = Path.Combine(adrDirectory, "001-use-net-core.md");
            if (!File.Exists(newAdrFile))
            {
                Console.WriteLine("Создаем новый ADR файл...");
                File.WriteAllText(newAdrFile, "## ADR 001: Использование .NET Core\n\nВ этом решении мы выбрали .NET Core для нашего проекта из-за его кросс-платформенности и поддержки контейнеров Docker.");
            }

            // Пример чтения существующего ADR файла
            if (File.Exists(newAdrFile))
            {
                string adrContent = File.ReadAllText(newAdrFile);
                Console.WriteLine("Содержимое ADR файла:\n");
                Console.WriteLine(adrContent);
            }
            else
            {
                Console.WriteLine("ADR файл не найден.");
            }
        }
    }
}