#include <iostream>
using namespace std;

// cube
int vol(int s)
{
    return s * s * s;
}

// cuboid
int vol(int l, int b, int h)
{
    return l * b * h;
}

// cylinder
float vol(float r, float h)
{
    return 3.14 * r * r * h;
}

int main()
{
    int s, l, b, h;
    float r, h2;

    cout << "cube: ";
    cin >> s;
    cout << vol(s) << endl;

    cout << "cuboid: ";
    cin >> l >> b >> h;
    cout << vol(l, b, h) << endl;

    cout << "cyl: ";
    cin >> r >> h2;
    cout << vol(r, h2) << endl;

    return 0;
}