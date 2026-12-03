module m
    implicit none
    !fact(n)=n!
contains
    function fact(x)
        integer, intent(in) :: x
        integer :: i, fact

        ! factorial begins with 1
        fact = 1
        ! then it is multiplied by integers until x
        do i = 2, x
            fact = fact * i
        end do
        ! the result of x! is going to be printed in p1a
    end function fact
end module m

program p1a
! Write a function that calculates the factorial of its integer argument
    use m
    implicit none
    integer :: x
    print*, "enter integer value x"
    read (*,*) x
    print *, fact(x)
end program p1a