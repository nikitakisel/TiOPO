//
//  ViewController.swift
//  TiOPO_LW7
//
//  Created by Никита Киселев on 09.10.2025.
//

import Cocoa
import Foundation

class Node<T> {
    var value: T
    var next: Node<T>?
    
    init(value: T, next: Node<T>? = nil) {
        self.value = value
        self.next = next
    }
}

protocol Dequeue {
    associatedtype Element
    func pushFront(value: Element)
    func pushBack(value: Element)
    func popFront() -> Element?
    func popBack() -> Element?
    func getFront() -> Element?
    func getBack() -> Element?
    func isEmpty() -> Bool
    func count() -> Int
    func clear()
}

class SinglyLinkedListDequeue<T>: Dequeue {
    private var head: Node<T>?
    private var tail: Node<T>?
    private var currentCount: Int = 0
    
    init() {}
    
    func pushFront(value: T) {
        let newNode = Node(value: value, next: head)
        head = newNode
        if tail == nil {
            tail = newNode
        }
        currentCount += 1
    }

    func pushBack(value: T) {
        let newNode = Node(value: value)
        if let currentTail = tail {
            currentTail.next = newNode
        } else {
            head = newNode
        }
        tail = newNode
        currentCount += 1
    }

    func popFront() -> T? {
        guard let oldHead = head else { return nil }
        
        let value = oldHead.value
        head = oldHead.next
        
        if head == nil {
            tail = nil
        }
        currentCount -= 1
        return value
    }

    func popBack() -> T? {
        guard let currentHead = head else { return nil }
        
        if currentHead.next == nil {
            head = nil
            tail = nil
            currentCount -= 1
            return currentHead.value
        }
        
        var currentNode = currentHead
        var previousNode: Node<T>? = nil
        
        while let nextNode = currentNode.next {
            previousNode = currentNode
            currentNode = nextNode
        }
        
        previousNode?.next = nil
        tail = previousNode
        currentCount -= 1
        return currentNode.value
    }

    func getFront() -> T? {
        return head?.value
    }

    func getBack() -> T? {
        return tail?.value
    }

    func isEmpty() -> Bool {
        return head == nil
    }

    func count() -> Int {
        return currentCount
    }

    func clear() {
        head = nil
        tail = nil
        currentCount = 0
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

