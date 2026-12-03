module collatz_mod
    implicit none

contains
    integer function collatz(n_i)

    ! iteration definition:
    ! n_(i+1)=n_i/2 when n_i=0 (mod 2)
    ! n_(i+1)=3*n_i+1 when n_i=1 (mod 2)

    ! update: i need to use kind to avoid infinite loop!!!
    ! kind 4 does not work well either for the last input value so 8 it is
        integer(8), intent(in) :: n_i
        integer :: n

        ! input used as function variable
        n = n_i

        ! iterations count starts at 0
        collatz = 0

        ! divide it as many times as possible until it reaches 1
        do while (n /= 1) ! n not equal to 1
        ! mod(a,b) gives whatever is left over after a/b. f.ex mod(3,2)=1
            if (mod(n, 2_8) == 0) then
                n = n/2_8
            else
                n = 3*n_8 +1_8
            end if

            ! add to the count
            collatz = collatz + 1
        end do
    end function collatz

end module collatz_mod

program p3
    use collatz_mod
    implicit none
    print*,"n_0= 10, 27, 827467313 gives the following iteration counts:"
    ! collatz(n0)
    print*, collatz(10_8)
    print*, collatz(27_8)
    print*, collatz(827467313_8)
end program p3