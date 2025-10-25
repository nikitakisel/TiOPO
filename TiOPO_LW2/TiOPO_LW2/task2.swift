//
//  task2.swift
//  TiOPO_LW2
//
//  Created by Никита Киселев on 06.10.2025.
//

import Foundation

// Задание 2
class ArithmeticProgression {
    static func findSumOfArithmeticProgression(a0: Int, d: Int, n: Int) -> Int {
        var num = a0
        var sum = a0
        
        for _ in 0..<n-1 {
            let result_num = num.subtractingReportingOverflow(1)
            if result_num.overflow {
                NSLog("Арифметическое переполнение при вычислении члена последовательности.")
                break
            }
            
            let result_sum = sum.subtractingReportingOverflow(1)
            if result_sum.overflow {
                NSLog("Арифметическое переполнение при вычислении суммы.")
                break
            }
            
            num += d
            sum += num
        }
        
        return sum
    }
}
