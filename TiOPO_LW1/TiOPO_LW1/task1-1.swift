//
//  task1-1.swift
//  TiOPO_LW1
//
//  Created by Никита Киселев on 02.10.2025.
//

import Foundation

func sqr1(_ x: Int) -> Int {                            // 11
    return x * x                                        // 12
}                                                       // 13


func task1_1() {                                        // 0
    let N = 10                                          // 1
    let a: [Int] = [5, 2, 7, -9, 4, 8, -1, 0, 3, 6]     // 2
    // Найдём сумму квадратов                           // 3
    // положительных элементов массива                  // 4
    var s = 0                                           // 5
    for i in 0..<N {                                    // 6
        if a[i] > 0 { s += sqr1(a[i]) }                 // 7
    }                                                   // 8
    print("Сумма квадратов равна: \(s)")                // 9
}                                                       // 10
