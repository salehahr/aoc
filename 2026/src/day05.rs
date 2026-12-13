use crate::helpers;

use std::collections::HashSet;


#[derive(Debug)]
enum Operation {
    Append(u8),
    Multiply(u8),
    Divide(u8),
    Arrow(u8, u8),
    Octal,
    Bksp,
}


fn string_to_op(s: &str) -> Operation {
    match s {
        s if s.contains("bksp") => Operation::Bksp,
        s if s.contains("oct") => Operation::Octal,
        s if s.contains("->") => {
            let parts: Vec<u8> = s.split("->")
                .map(|p| p.parse::<u8>().unwrap())
                .collect();
            Operation::Arrow(parts[0], parts[1])
        },
        s if s.contains("*") => Operation::Multiply(s.replace("*", "").parse::<u8>().unwrap()),
        s if s.contains("/") => Operation::Divide(s.replace("/", "").parse::<u8>().unwrap()),
        _ => Operation::Append(s.parse::<u8>().unwrap()),
    }
}


fn get_numbers(buttons: &[String]) -> (Vec<u8>, Vec<Operation>) {
    let numbers: Vec<u8> = buttons.iter()
        .map(|b| b.parse::<u8>())
        .filter(|b| b.is_ok())
        .map(|b| b.unwrap())
        .collect();

    let operations: Vec<Operation> = buttons.iter()
        .map(|b| b.to_string())
        .map(|s| string_to_op(&s))
        .collect();
    
    (numbers, operations)
}


fn is_backspace_unnecessary(prev_op: &Operation) -> bool {
    match prev_op {
        Operation::Bksp => true,
        Operation::Append(_) => true,
        Operation::Divide(_) => true,
        Operation::Arrow(_, _) => true,
        _ => false,
    }
}

fn is_octal_unnecessary(prev_op: &Operation) -> bool {
    match prev_op {
        Operation::Divide(_) => true,
        _ => false,
    }
}

fn is_arrow_unnecessary(n1: u8, n2: u8, from: u8) -> bool {
    n1 != from && n2 != from
}

fn eval_res(num: u8, op: &Operation) -> u16 {
    match op {
        Operation::Append(n) => num as u16 * 10 + *n as u16,
        Operation::Multiply(n) => num as u16 * *n as u16,
        Operation::Divide(n) => (num as f32 / *n as f32).floor() as u16,
        Operation::Arrow(_, _) => eval_from(num, op) as u16,
        Operation::Octal => String::from(format!("{:o}", num)).parse::<u16>().unwrap(),
        Operation::Bksp => num as u16 / 10,
    }
}

fn eval_from(num: u8, op: &Operation) -> u8 {
    if let Operation::Arrow(from, to) = *op {
        if num >= 10 {
            let mut left = num / 10;
            let mut right = num % 10;
            if left != from && right != from {
                return num;
            }

            if left == from {
                left = to;
            }
            if right == from {
                right = to;
            }
            return left * 10 + right;
        } else {
            if num == from {
                return to;
            }
        }
    }
    num
}


pub fn solve(data_filepath: &str, part: usize) {
    let data: String = helpers::read_string(data_filepath);
    let data: Vec<String> = data.split(" ")
        .map(|s| s.replace("[", "").replace("]", ""))
        .collect();
    dbg!(&data);

    let (numbers, operations) = get_numbers(&data);

    let mut seen: HashSet<u16> = HashSet::new();

    for n1 in &numbers {
        println!("{n1}: {n1}");
        seen.insert(*n1 as u16);

        for op1 in &operations {
            let res_op1 = eval_res(*n1, op1);
            seen.insert(res_op1);
            println!("{res_op1}: {n1} {:?}", op1);
            for op2 in &operations {
                match *op2 {
                    Operation::Bksp if is_backspace_unnecessary(op1) => continue,
                    Operation::Octal if is_octal_unnecessary(op1) => continue,
                    Operation::Arrow(from, _) => {
                        if let Operation::Append(n2) = *op1 {
                            if is_arrow_unnecessary(*n1, n2, from) {
                                continue;
                            }
                        }
                    }
                    _ => {},
                }

                let res_op2 = eval_res(res_op1 as u8, op2);
                seen.insert(res_op2);
                println!("{res_op2}: {n1} {:?} {:?}", op1, op2);
            }
        }
    }

    let ans = seen.iter().sum::<u16>();
    if part == 1 {
        assert_eq!(ans, 8144)
    } else {
        assert_eq!(ans, 1932)
    }
}
