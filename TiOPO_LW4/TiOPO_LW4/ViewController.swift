//
//  ViewController.swift
//  TiOPO_LW4
//
//  Created by Никита Киселев on 05.10.2025.
//

import Cocoa
import Foundation

// Вариант 13
class StringReplacer {

    func replace(originalString: String, searchString: String, replacementString: String) -> String {
        print("1,", terminator: "")
        guard !searchString.isEmpty else {                                                      // 1
            print("2")
            return originalString                                                               // 2
        }

        var result = ""                                                                         // 3
        print("3,", terminator: "")
        var currentIndex = originalString.startIndex                                            // 4
        print("4,", terminator: "")

        while currentIndex < originalString.endIndex {                                          // 5
            // Проверяем, начинается ли originalString в currentIndex с searchString
            // путем сравнения символов.
            var match = true                                                                    // 6
            var tempSearchIndex = searchString.startIndex                                       // 7
            var tempOriginalIndex = currentIndex                                                // 8

            // Проверяем, есть ли достаточно символов в originalString, чтобы вместить searchString
            let remainingLength = originalString.distance(from: tempOriginalIndex, to: originalString.endIndex)                                                        // 9
            print("5,6,7,8,9,10,", terminator: "")
            if remainingLength < searchString.count {                                           // 10
                match = false // Недостаточно символов для полного совпадения                   // 11
                print("11,", terminator: "")
            } else {
                // Посимвольное сравнение
                while tempSearchIndex < searchString.endIndex {                                 // 12
                    print("12,13,", terminator: "")
                    if originalString[tempOriginalIndex] != searchString[tempSearchIndex] {     // 13
                        print("14,15,", terminator: "")
                        match = false                                                           // 14
                        break                                                                   // 15
                    }
                    tempOriginalIndex = originalString.index(after: tempOriginalIndex)          // 16
                    tempSearchIndex = searchString.index(after: tempSearchIndex)                // 17
                    print("16,17,", terminator: "")
                }
            }

            print("18,", terminator: "")
            if match {                                                                          // 18
                // Если найдено совпадение, добавляем replacementString в результат
                result.append(replacementString)                                                // 19
                // Перемещаем currentIndex за найденную подстроку
                currentIndex = originalString.index(currentIndex, offsetBy: searchString.count) // 20
                print("19,20,", terminator: "")
            } else {
                // Если совпадения нет, добавляем текущий символ из originalString в результат
                result.append(originalString[currentIndex])                                     // 21
                // Перемещаем currentIndex на следующий символ
                currentIndex = originalString.index(after: currentIndex)                        // 22
                print("21,22,", terminator: "")
            }
        }

        print("23")
        return result                                                                           // 23
    }
}


class ViewController: NSViewController {

    override func viewDidLoad() {
        super.viewDidLoad()
        // Do any additional setup after loading the view.
    }

    override var representedObject: Any? {
        didSet {
        // Update the view, if already loaded.
        }
    }


}

