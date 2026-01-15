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

_start:

li s3, 10              # N = 10
la s0, A
slli s4, s3, 2        # s4 = N * 4
li s1, 4              # i = 4(bytes)
addi t4,s4,-4

iloop:
    add s2,s0, s4          # &A[j]
    add s5,s0, s1          # &A[i]
    lw s8, -4(s2) # A[j]
    lw s9, -8(s2) # A[j-1]
    addi s1, s1, 4
jloop:
        
        blt s8, s9, store_j_1
        mv t0, s8
        mv t1, s9
        j end_if
store_j_1:
        mv t0, s9
        mv t1, s8
end_if:

        sw t0, -4(s2)
        sw t1, -8(s2)   # A[j-1]
		addi s2, s2, -4       # -4 bytes είναι το προηγούμενο στοιχείο του A (pointer -= 4)
        mv s8, t1
        lw s9, -8(s2) # A[j-1]
        bne s2, s5, jloop

	ble s1, t4, iloop


# mv   t0, s0        # t0 = &A[0]
# li t1, 0

# print_loop:
#     slli t4, t1, 2
#     add  t0, s0, t4    # FIX: use base of A, not s2

#     addi a0, x0, 1
#     lw   a1, 0(t0)
#     ecall

#     la   a1, space
#     addi a0, x0, 4
#     ecall

#     addi t1, t1, 1
#     blt  t1, s3, print_loop


# # newline after array
# la   a1, newline
# addi a0, x0, 4
# ecall


exit:
	ebreak


# .org 0x400
.data
# space:   .string " "
# newline: .string "\n"

A:  .word 99, 80, 2, 69, 33, 36, 13, 65, 75, 32