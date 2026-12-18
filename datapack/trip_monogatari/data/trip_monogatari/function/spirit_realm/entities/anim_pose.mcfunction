# Smooth SLERP Pose Animator for 8 Heroic Spirit/Sentinel Rigs (interpolation_duration=16)
data modify entity @s start_interpolation set value 0
# POSE 0 (Idle/Float/Guard): gentle breathing halo rotation + wing/arm hover
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.halo] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.087f,0.996f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.halo] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,-0.087f,0.996f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.wing_l] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.070f,0.998f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.wing_l] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,-0.052f,0.999f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.wing_r] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,-0.070f,0.998f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.wing_r] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.052f,0.999f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.head] run data modify entity @s transformation.left_rotation set value [0.035f,0.0f,0.0f,0.999f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.head] run data modify entity @s transformation.left_rotation set value [-0.035f,0.0f,0.0f,0.999f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.arm_l] run data modify entity @s transformation.left_rotation set value [0.052f,0.0f,0.035f,0.998f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.arm_l] run data modify entity @s transformation.left_rotation set value [-0.052f,0.0f,-0.035f,0.998f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 0 if entity @s[tag=tm.se_role.arm_r] run data modify entity @s transformation.left_rotation set value [-0.052f,0.0f,-0.035f,0.998f]
execute if score #se_pose tm.se_pose matches 0 if score #se_anim tm.se_anim matches 1 if entity @s[tag=tm.se_role.arm_r] run data modify entity @s transformation.left_rotation set value [0.052f,0.0f,0.035f,0.998f]
# POSE 1 (Talk / Explain / Listen): welcoming head tilt & open arms
execute if score #se_pose tm.se_pose matches 1 if entity @s[tag=tm.se_role.head] run data modify entity @s transformation.left_rotation set value [0.087f,0.087f,0.0f,0.992f]
execute if score #se_pose tm.se_pose matches 1 if entity @s[tag=tm.se_role.arm_l] run data modify entity @s transformation.left_rotation set value [-0.174f,0.0f,0.174f,0.969f]
execute if score #se_pose tm.se_pose matches 1 if entity @s[tag=tm.se_role.arm_r] run data modify entity @s transformation.left_rotation set value [-0.174f,0.0f,-0.174f,0.969f]
execute if score #se_pose tm.se_pose matches 1 if entity @s[tag=tm.se_role.halo] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.259f,0.966f]
# POSE 2 (Recognize / Grant Spirit Soul / Acknowledge Success): uplifted blessing arms + radiant wing spread!
execute if score #se_pose tm.se_pose matches 2 if entity @s[tag=tm.se_role.arm_l] run data modify entity @s transformation.left_rotation set value [-0.342f,0.0f,0.259f,0.903f]
execute if score #se_pose tm.se_pose matches 2 if entity @s[tag=tm.se_role.arm_r] run data modify entity @s transformation.left_rotation set value [-0.342f,0.0f,-0.259f,0.903f]
execute if score #se_pose tm.se_pose matches 2 if entity @s[tag=tm.se_role.wing_l] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.259f,0.966f]
execute if score #se_pose tm.se_pose matches 2 if entity @s[tag=tm.se_role.wing_r] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,-0.259f,0.966f]
execute if score #se_pose tm.se_pose matches 2 if entity @s[tag=tm.se_role.halo] run data modify entity @s transformation.left_rotation set value [0.0f,0.0f,0.500f,0.866f]
