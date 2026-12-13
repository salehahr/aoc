use crate::helpers;

use std::iter::zip;
use std::collections::HashSet;

// Returns true if strings match (takes wildcards into account)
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

// Given a set of `instructions` and the barcode's `unique_chars`,
// returns a vector of the resulting instructions, with the wildcards replaced.
// - conditions are stricter for p1: all wildcards are replaced will all possible combinations
// - conditions are relaxed for p2: only replace the last wildcard
fn replace_wildcards(instructions: &str, unique_chars: &HashSet<char>, part: usize) -> Vec<String> {
    let wildcard_pos: usize = instructions.rfind('?').unwrap();

    let inst_start: &str = &instructions[..wildcard_pos];
    let inst_end: &str = &instructions[wildcard_pos+1..];

    let mut results: Vec<String> = Vec::new();
    for uch in unique_chars {
        let new_instructions: String = inst_start.to_string() + &uch.to_string() + &inst_end.to_string();
        if new_instructions.contains('?') && part == 1 {
           results.append(&mut replace_wildcards(&new_instructions, unique_chars, part));
        } else {
            results.push(new_instructions);
        }
    }
    results
}

// Returns true if repetition of `instructions` results in `barcode`.
fn are_instructions_valid(barcode: &String, instructions: &str) -> bool {
    let min_repeats = barcode.len() as f32 / instructions.len() as f32;
    let repeated_instructions = instructions.repeat(min_repeats.ceil() as usize);
    match_strings(&repeated_instructions, barcode)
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

        for pos in 0..barcode.len() {
            let instructions: &str = &barcode[..pos+1];

            if are_instructions_valid(&barcode, instructions) {
                if instructions.contains('?') {
                    let complete_instructions = replace_wildcards(instructions, &unique_chars, part);
                    if !complete_instructions.iter().any(|i| are_instructions_valid(&barcode, &i)) {
                        continue;
                    }
                }

                ans += instructions.len();
                break;
            }
        }

    }

    if part == 1 {
        assert_eq!(ans, 8144)
    } else {
        assert_eq!(ans, 1932)
    }
}
