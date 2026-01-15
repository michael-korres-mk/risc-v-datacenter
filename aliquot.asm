# .org 0x200
.text
.globl _start

# t0 = what to persist
# t1 = temp variable to hold data, instead of re-reading

# s0 = A
# s1 = i in bytes
# s2 = j in bytes
# s3 = N
# s4 = N in bytes

# Γίνεται η υπόθεση ότι το s0 (a) θα πάρει τιμές από 2 εώς 99999

_start:

li s0, 12              # a = 12
li s1, 50              # maxloops = 12
la s5, mem             
la s6, mem             

loop:

    li s2,1 # sum = 1 , γτ όλα διαιρούνται με 1
    li s3,2 # d = 2 , ο πρώτος διαιρέτης

next_div:
        rem t0, s0, s3      # t0 = a % d
        bne t0, 0, not_div
        add s2, s2, s3
        mul t6, s3, s3
        ble t6,s0,next_div

not_div:
        addi s3, s3, 1
        sw s2, 0(s6)
        addi s6,s6,4
        mv s0, s2

    addi s1,s1,-1
	bne s1,$zero , loop


mv t0, s5        # t0 = &A[0]
li t1, 0

print_loop:
    slli t4, t1, 2
    add  t0, s0, t4

    addi a0, x0, 1
    lw   a1, 0(t0)
    ecall

    la   a1, space
    addi a0, x0, 4
    ecall

    addi t1, t1, 1
    blt  t1, s3, print_loop


# newline after array
la   a1, newline
addi a0, x0, 4
ecall


exit:
	ebreak


# .org 0x400
.data
space:   .string " "
newline: .string "\n"

mem: .word 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, 0, 0