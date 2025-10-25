//
//  ViewController.swift
//  TiOPO_LW6
//
//  Created by Никита Киселев on 09.10.2025.
//

import Cocoa
import Foundation

class Convertator {
    static func contert2to16(binNumber: String) -> String {
        func convertNumberTo16(number: Int) -> String {
            if number < 10 {
                return String(number)
            } else {
                switch(number){
                case 10:
                    return "A"
                case 11:
                    return "B"
                case 12:
                    return "C"
                case 13:
                    return "D"
                case 14:
                    return "E"
                default:
                    return "F"
                }
            }
        }
        
        func convert2to10(binNumber: String) -> Int? {
            let binNumberLen = binNumber.count
            var decimalNumber = 0
            let charArray = Array(binNumber)

            for i in 0..<binNumberLen {
                let char = charArray[i]
                
                guard let digit = char.wholeNumberValue, digit == 0 || digit == 1 else {
                    return nil
                }
                
                let decimalNumberChecking = decimalNumber.subtractingReportingOverflow(1)
                if decimalNumberChecking.overflow {
                    return nil
                }
                
                let exponent = binNumberLen - 1 - i
                let powerOfTwo = 1 << exponent
                decimalNumber += digit * powerOfTwo
            }
            
            return decimalNumber
        }
        
        guard var decimalNumber = convert2to10(binNumber: binNumber) else {
            return "nil"
        }
        
        var hexNumber = ""
        while (decimalNumber > 0) {
            hexNumber = convertNumberTo16(number: decimalNumber % 16) + hexNumber
            decimalNumber /= 16
        }
        
        return hexNumber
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

