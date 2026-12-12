use crate::helpers;
use std::iter::zip;
use std::collections::HashSet;

fn match_strings(s1: &String, s2: &String) -> bool {
    for (a, b) in zip(s1.chars(), s2.chars()) {
        if a == b || a == '?' || b == '?' {
            continue;
        } else {
            return false;
        }
    }
    true
}

fn is_smallest_instruction(barcode: &String, comb: &String) -> bool {
    let mul = barcode.len() as f32 / comb.len() as f32;
    let rep_comb = comb.repeat(mul.ceil() as usize);
    match_strings(&rep_comb, barcode)
}

pub fn solve(data_filepath: &str, part: usize) {
    let data = if part == 1 {
        helpers::read_lines(data_filepath)
    } else {
        vec!(helpers::read_string(data_filepath).replace("\n", ""))
    };

    let mut ans = 0;

    for barcode in data {
        let unique_chars: HashSet<char> = HashSet::from_iter(barcode.replace("?", "").chars());
        if unique_chars.is_empty() || unique_chars.len() == 1 {
            ans += 1;
            continue;
        }

        let first_ch = barcode.chars().next().unwrap().to_string();
        let mut to_explore: Vec<String> = vec!(first_ch);

        while !to_explore.is_empty() {
            let comb = to_explore.remove(0);

            match comb.chars().last().unwrap() {
                '?' => {
                    for next_ch in &unique_chars {
                        let next_comb = comb[..comb.len()-1].to_string() + &next_ch.to_string();
                        to_explore.push(next_comb);
                    }
                },
                _ => {
                    if is_smallest_instruction(&barcode, &comb) {
                        ans += comb.len();
                        break;
                    }

                    let next_ch = &barcode[comb.len()..comb.len()+1];
                    let next_comb = comb.clone() + &next_ch.to_string();
                    to_explore.push(next_comb);
                },
            }
        }

    }

    println!("{ans}");
}
