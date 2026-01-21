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

# Uarch1
# cycles = 41283 + 

# Uarch2
# cycles = 41283

# Uarch2
# cycles = 35185

# Uarch4

_start:

li s0, 88888              # a = 12
li s1, 50              # maxloops
la s5, mem             
la s6, mem             

loop:

    li s3,2 # d = 2 , ο πρώτος διαιρέτης
    li s2,1 # sum = 1 , γτ όλα διαιρούνται με 1
    mul t6, s3, s3
    addi s1,s1,-1
    rem t0, s0, s3      # t0 = a % d

div_loop:   
        bgt t6, s0, end_div
        bne t0, zero, next_d
        
        div t1, s0, s3     # t1 = a / d
        add s2, s2, s3

        beq t1, s3, next_d # skip if same (perfect square)
        add s2, s2, t1
next_d:
        addi s3, s3, 1
        mul t6, s3, s3
        rem t0, s0, s3      # t0 = a % d

        j div_loop
end_div:
        sw s2, 0(s6)
        addi s6,s6,4
        mv s0, s2

	bne s1,zero , loop

# li t0, 0              # i = 0
# li s1, 50             # elements to print
# la s5, mem         # base pointer (DO NOT CHANGE IT)

# print:
#     beq t0, s1, end_print

#     slli t1, t0, 2    # offset = i*4
#     add t2, s5, t1    # t2 = &mem[i]
#     lw a1, 0(t2)      # a1 = mem[i]

#     li a0, 1          # print_int
#     ecall

#     la a1, newline
#     li a0, 4          # print_string
#     ecall

#     addi t0, t0, 1
#     j print

# # newline after array
# la   a1, newline
# addi a0, x0, 4
# ecall

# end_print:



exit:
	ebreak


# .org 0x400
.data
# space:   .string " "
# newline: .string "\n"

mem: .word 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0