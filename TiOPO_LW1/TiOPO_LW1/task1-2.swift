//
//  task1-2.swift
//  TiOPO_LW1
//
//  Created by Никита Киселев on 02.10.2025.
//

import Foundation

func sqr2(_ x: Int) -> Int {                            // 12
    return x * x                                        // 13
}                                                       // 14


func task1_2() {                                        // 0
    let N = 10                                          // 1
    let a: [Int] = [5, 2, 7, -9, 4, 8, -1, 0, 3, 6]     // 2
    // Найдём сумму квадратов                           // 3
    // положительных элементов массива                  // 4
    var s = 0                                           // 5
    for i in 0..<N {                                    // 6
        if a[i] > 0 {                                   // 7.0
            s += sqr2(a[i])                             // 7.1
        }                                               // 8
    }                                                   // 9
    print("Сумма квадратов равна: \(s)")                // 10
}                                                       // 11
