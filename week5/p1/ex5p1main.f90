program p1b
    use mymod
    implicit none
    ! compare mysin to sin
    ! value of sin(0.5) when in mysin m is 2 and 4
    print *,"sin(0.5) is", sin(0.5)
    ! sin(x,m)
    print *,"sin(0.5) expansion at m=2 gives", mysin(0.5, 2)
    print *,"sin(0.5) expansion at m=4 gives", mysin(0.5, 4)
end program p1b