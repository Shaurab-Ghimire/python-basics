// #include <iostream>
// using namespace std;
// int main()
// {
//     int a, b, sum = 0;
//     cout << "enter the numbers:";
//     cin >> a >> b;
//     sum = a + b;
//     cout << "the sum of the given number is:" << sum;
//     return 0;
// }

// #include <iostream>
// using namespace std;
// int main()
// {
    //     int r, area = 0;
    //     cout << "enter the radius of the given circle:";
    //     cin >> r;
    //     area = 3.14 * r * r;
    //     cout << "the  area of the given circle is:" << area;
    //     return 0;
//     // }

// #include <iostream>
// using namespace std;
// int main()
// {
// string name;
// cout<<"enter your name";
// cin>>name;
// cout<<"welcome ,"<<name;
// return 0;




// // }

    
// # LAB REPORT

// ## Lab Name

// Program to Display Numbers (1–100) in Words Using Arrays in C++

// ---

// ## Objective

// To learn the use of arrays in C++ by converting numbers from 1 to 100 into words.

// ---

// ## Theory

// An array is a collection of similar data types stored in contiguous memory locations.
// In this experiment, arrays are used to store the word representation of numbers.

// Two arrays are used:

// * One array for numbers from 0–19 (ones place and special numbers).
// * Another array for multiples of ten such as twenty, thirty, forty, etc.

// The user enters a number between 1 and 100, and the program displays the number in words using array indexing.

// Important concepts used:

// * Arrays
// * Conditional statements (`if-else`)
// * User input and output (`cin` and `cout`)
// * Arithmetic operations

// ---

// ## Program

// ```cpp id="lkrzvx"
#include <iostream>
using namespace std;

int main()
{
    int num;

    string ones[] = {
        "Zero", "One", "Two", "Three", "Four",
        "Five", "Six", "Seven", "Eight", "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen",
        "Fourteen", "Fifteen", "Sixteen",
        "Seventeen", "Eighteen", "Nineteen"
    };

    string tens[] = {
        "", "", "Twenty", "Thirty", "Forty",
        "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
    };

    cout << "Enter a number between 1 and 100: ";
    cin >> num;

    if(num >= 0 && num < 20)
    {
        cout << ones[num];
    }
    else if(num >= 20 && num < 100)
    {
        cout << tens[num / 10];

        if(num % 10 != 0)
        {
            cout << " " << ones[num % 10];
        }
    }
    else if(num == 100)
    {
        cout << "One Hundred";
    }
    else
    {
        cout << "Invalid Input";
    }

    return 0;
}
// ```

// ---

// ## Output

// ```cpp id="gcyzsa"
// Enter a number between 1 and 100: 45
// Forty Five
// ```

// ---

// ## Conclusion

// From this experiment, we learned:

// * How arrays can store words of numbers.
// * How to access array elements using indexes.
// * How to convert numeric values into word format.
// * The use of conditional statements and arithmetic operators in C++.
