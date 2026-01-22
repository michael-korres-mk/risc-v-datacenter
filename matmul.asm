# .org 0x200
.text
.globl _start

_start:


la s0, B
la s1, B_t

li s3, 4             # N = 4
li s4, 0              # i = 0(bytes)
li s7, 0              # sum = 0

li t0, 0              # row offset = i * N * 4
slli t6, s3, 2        # t6 = N * 4


# Transposition

transpose_iloop:
    li s5, 0          # j = 0 (bytes)

    add t4, s0, t0    # t4 = &B[i][0]
    add t5, s1, s4    # t5 = &B_t[0][i]

transpose_jloop:

		lw s8, 0(t4) # B[i][j]
		sw s8, 0(t5) # B_t[j][i]


		addi s5, s5, 4
		add t5, t5, t6


		addi t4, t4, 4       # next B[i][j+1]
		bne s5, t6, transpose_jloop

addi s4, s4, 4
add t0, t0, t6    # next row
bne s4, t6, transpose_iloop



la s0, A
la s1, B_t
la s2, C

li s3, 4              # N = 4
li s4, 0              # i = 0(bytes)
li s7, 0              # sum = 0

li t0, 0              # row offset = i * N * 4
slli t6, s3, 2        # t6 = N * 4

iloop:
    li s5, 0          # j = 0 (bytes)
    add t5, s2, t0    # t5 = &C[i][0]
	add t2, s1, zero  # reset &Β_t[0][0]

jloop:
	    add t1, s0, t0     # reset &A[i][0]
		li s7,0 # sum = 0
		li s6, 0 # k = 0

kloop:
		lw s8, 0(t1) # A[i][k]
		lw s9, 0(t2) # B[j][k]

		addi t1, t1, 4       # +4 bytes είναι το επόμενο στοιχείο της γραμμής του A (pointer += 4)
		addi s6, s6, 4       # κ += 4 (bytes)
		# sum_k = A[i][k]*B[j][k]
		mul s10, s8, s9
		addi t2, t2, 4       # +4 bytes είναι το επόμενο στοιχείο της γραμμής του Β_t (pointer += 4)
		# sum += sum_k
		add s7,s7,s10
		bne t6, s6, kloop

	add t3, t5, s5    # t3 = &C[i][j]
	addi s5, s5, 4
	sw s7, 0(t3)

	bne s5, t6, jloop

	addi s4, s4, 4
	add t0, t0, t6    # next row
	bne s4, t6, iloop

# s2 = base address of C
# s3 = N

# li t1, 0          # i = 0
# print_i:
#     li t2, 0      # j = 0
# 	# sll t3, t1, s3      # i*N
# 	mul t3, t1, s3 
#     print_j:
#         add t4, t3, t2      # i*N + j
#         slli t4, t4, 2      # *4
#         add t0, s2, t4      # &C[i][j]

# 		addi a0 x0 1        # print_int ecall
#         # li a7, 1
#         lw a1, 0(t0)
#         ecall               # print int

#         la a1, space
#         # li a7, 4
# 		addi a0 x0 4        # print_int ecall
#         ecall               # print space

#         addi t2, t2, 1
#         blt t2, s3, print_j

#     la a1, newline
# 	addi a0 x0 4        # print_int ecall
#     # li a7, 4
#     ecall                   # new row

#     addi t1, t1, 1
#     blt t1, s3, print_i



exit:
	ebreak




# .org 0x400
.data
space:   .string " "
newline: .string "\n"


A:  .word	3, 8, 9, 0
	.word	1, 7, 3, 2
	.word	5, 6, 4, 7
	.word	9, 7, 5, 5
	
B:  .word	6, 0, 5, 6
	.word	5, 0, 9, 9
	.word	3, 1, 9, 3
	.word	5, 4, 1, 1

B_t:  
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0

C:  .word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	