module mymod
    implicit none
contains
! elemental function lets it calculate value for all elements of an array
! fact(n)=n!
    elemental function fact(n)
        integer, intent(in) :: n
        integer :: fact,i
        fact = 1
        do i = 2,n
            fact = fact * i
        end do
    end function fact

! input arguments: the function should get the value of x
! and the upper limit of the summation in the expansion m SO
! sin(x,m)=sum from 0 to m ((-1)^n*x^(2n+1))/(2n+1)!
! fact function for the (2n+1)! part
    elemental function mysin(x,m)
    ! input
        real, intent(in) :: x
        integer, intent(in) :: m
    
        integer :: n
        real :: mysin
        mysin = 0
        ! sum from 0 to m
        do n = 0, m
            mysin = mysin +(-1)**n * x**(2*n+1)/fact(2*n+1)
        end do
    end function mysin
end module mymod