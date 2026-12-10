// Made with Blockbench MCP headless 1.10.1
// Exported for Minecraft version 1.17 or later with Mojang mappings
// Paste this class into your mod and generate all required imports


public class AbyssalOverlordModel<T extends AbyssalOverlordEntity> extends EntityModel<T> {
	// This layer location should be baked with EntityRendererProvider.Context in the entity renderer and passed into this model's constructor
	public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(new ResourceLocation("modid", "abyssaloverlordmodel"), "main");
	private final ModelPart root;
	private final ModelPart body;
	private final ModelPart neck;
	private final ModelPart head;
	private final ModelPart jaw_lower;
	private final ModelPart horn_top_left;
	private final ModelPart horn_top_right;
	private final ModelPart horn_mid_left;
	private final ModelPart horn_mid_right;
	private final ModelPart horn_bottom_left;
	private final ModelPart horn_bottom_right;
	private final ModelPart spine_crystals;
	private final ModelPart leg_front_left;
	private final ModelPart forearm_front_left;
	private final ModelPart claw_front_left;
	private final ModelPart leg_front_right;
	private final ModelPart forearm_front_right;
	private final ModelPart claw_front_right;
	private final ModelPart leg_back_left;
	private final ModelPart shin_back_left;
	private final ModelPart claw_back_left;
	private final ModelPart leg_back_right;
	private final ModelPart shin_back_right;
	private final ModelPart claw_back_right;
	private final ModelPart tail_base;
	private final ModelPart tail_segment_1;
	private final ModelPart tail_segment_2;
	private final ModelPart tail_segment_3;
	private final ModelPart tail_tip;

	public AbyssalOverlordModel(ModelPart root) {
		this.root = root.getChild("root");
		this.body = this.root.getChild("body");
		this.neck = this.body.getChild("neck");
		this.head = this.neck.getChild("head");
		this.jaw_lower = this.head.getChild("jaw_lower");
		this.horn_top_left = this.head.getChild("horn_top_left");
		this.horn_top_right = this.head.getChild("horn_top_right");
		this.horn_mid_left = this.head.getChild("horn_mid_left");
		this.horn_mid_right = this.head.getChild("horn_mid_right");
		this.horn_bottom_left = this.head.getChild("horn_bottom_left");
		this.horn_bottom_right = this.head.getChild("horn_bottom_right");
		this.spine_crystals = this.body.getChild("spine_crystals");
		this.leg_front_left = this.body.getChild("leg_front_left");
		this.forearm_front_left = this.leg_front_left.getChild("forearm_front_left");
		this.claw_front_left = this.forearm_front_left.getChild("claw_front_left");
		this.leg_front_right = this.body.getChild("leg_front_right");
		this.forearm_front_right = this.leg_front_right.getChild("forearm_front_right");
		this.claw_front_right = this.forearm_front_right.getChild("claw_front_right");
		this.leg_back_left = this.body.getChild("leg_back_left");
		this.shin_back_left = this.leg_back_left.getChild("shin_back_left");
		this.claw_back_left = this.shin_back_left.getChild("claw_back_left");
		this.leg_back_right = this.body.getChild("leg_back_right");
		this.shin_back_right = this.leg_back_right.getChild("shin_back_right");
		this.claw_back_right = this.shin_back_right.getChild("claw_back_right");
		this.tail_base = this.body.getChild("tail_base");
		this.tail_segment_1 = this.tail_base.getChild("tail_segment_1");
		this.tail_segment_2 = this.tail_segment_1.getChild("tail_segment_2");
		this.tail_segment_3 = this.tail_segment_2.getChild("tail_segment_3");
		this.tail_tip = this.tail_segment_3.getChild("tail_tip");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition root = partdefinition.addOrReplaceChild("root", CubeListBuilder.create(), PartPose.offset(0.0F, 24.0F, 0.0F));

		PartDefinition body = root.addOrReplaceChild("body", CubeListBuilder.create().texOffs(128, 0).addBox(-11.0F, -1.0F, -4.0F, 22.0F, 9.0F, 18.0F, new CubeDeformation(0.0F))
		.texOffs(0, 119).addBox(-9.0F, -9.0F, -10.0F, 18.0F, 8.0F, 18.0F, new CubeDeformation(0.0F))
		.texOffs(0, 92).addBox(-13.0F, -18.0F, -16.0F, 26.0F, 9.0F, 18.0F, new CubeDeformation(0.0F))
		.texOffs(0, 64).addBox(-15.0F, -28.0F, -20.0F, 30.0F, 10.0F, 18.0F, new CubeDeformation(0.0F))
		.texOffs(128, 27).addBox(-11.0F, -30.0F, -10.0F, 22.0F, 7.0F, 12.0F, new CubeDeformation(0.0F))
		.texOffs(128, 46).addBox(-11.0F, -19.0F, 2.0F, 22.0F, 10.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(184, 46).addBox(-9.0F, -10.0F, 8.0F, 18.0F, 9.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(0, 145).addBox(-15.0F, -23.0F, -23.0F, 12.0F, 10.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(0, 145).mirror().addBox(3.0F, -23.0F, -23.0F, 12.0F, 10.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(32, 145).addBox(-5.0F, -16.0F, -22.0F, 10.0F, 8.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(196, 27).addBox(-15.0F, -30.0F, -19.0F, 7.0F, 3.0F, 9.0F, new CubeDeformation(0.0F))
		.texOffs(196, 27).mirror().addBox(8.0F, -30.0F, -19.0F, 7.0F, 3.0F, 9.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, -28.0F, 0.0F));

		PartDefinition chest_crystal_r1 = body.addOrReplaceChild("chest_crystal_r1", CubeListBuilder.create().texOffs(230, 64).addBox(-3.0F, -3.0F, -2.0F, 6.0F, 6.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -12.0F, -23.0F, 0.0F, 0.0F, 0.7854F));

		PartDefinition neck = body.addOrReplaceChild("neck", CubeListBuilder.create().texOffs(52, 23).addBox(-8.0F, -8.0F, -6.0F, 16.0F, 8.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(52, 38).addBox(-5.0F, -10.0F, -5.0F, 10.0F, 2.0F, 5.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, -23.0F, -20.0F));

		PartDefinition head = neck.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-8.0F, -9.0F, -10.0F, 16.0F, 12.0F, 10.0F, new CubeDeformation(0.0F))
		.texOffs(0, 22).addBox(-9.0F, -9.0F, -12.0F, 18.0F, 3.0F, 5.0F, new CubeDeformation(0.0F))
		.texOffs(52, 0).addBox(-5.0F, -4.0F, -19.0F, 10.0F, 5.0F, 9.0F, new CubeDeformation(0.0F))
		.texOffs(0, 49).addBox(-11.0F, -4.0F, -9.0F, 3.0F, 7.0F, 8.0F, new CubeDeformation(0.0F))
		.texOffs(0, 49).mirror().addBox(8.0F, -4.0F, -9.0F, 3.0F, 7.0F, 8.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(22, 49).addBox(-5.0F, 1.0F, -18.0F, 10.0F, 2.0F, 2.0F, new CubeDeformation(0.0F))
		.texOffs(22, 53).addBox(-6.0F, 1.0F, -16.0F, 2.0F, 2.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(22, 53).mirror().addBox(4.0F, 1.0F, -16.0F, 2.0F, 2.0F, 6.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, -3.0F, -6.0F));

		PartDefinition jaw_lower = head.addOrReplaceChild("jaw_lower", CubeListBuilder.create().texOffs(0, 31).addBox(-6.0F, 0.0F, -14.0F, 12.0F, 4.0F, 14.0F, new CubeDeformation(0.0F))
		.texOffs(52, 15).addBox(-5.0F, 3.0F, -15.0F, 10.0F, 3.0F, 5.0F, new CubeDeformation(0.0F))
		.texOffs(38, 53).addBox(-4.0F, -1.0F, -13.0F, 8.0F, 1.0F, 2.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 3.0F, -3.0F));

		PartDefinition horn_top_left = head.addOrReplaceChild("horn_top_left", CubeListBuilder.create(), PartPose.offset(-5.0F, -9.0F, -3.0F));

		PartDefinition horn_top_left_3_r1 = horn_top_left.addOrReplaceChild("horn_top_left_3_r1", CubeListBuilder.create().texOffs(112, 0).addBox(-2.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.0F, -10.0F, 2.0F, -0.6632F, 0.0F, 0.1745F));

		PartDefinition horn_top_left_2_r1 = horn_top_left.addOrReplaceChild("horn_top_left_2_r1", CubeListBuilder.create().texOffs(96, 9).addBox(-2.0F, -6.0F, -2.0F, 4.0F, 6.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-1.0F, -5.0F, 0.0F, -0.4887F, 0.0F, -0.1047F));

		PartDefinition horn_top_left_1_r1 = horn_top_left.addOrReplaceChild("horn_top_left_1_r1", CubeListBuilder.create().texOffs(96, 0).addBox(0.0F, -5.0F, -4.0F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-2.0F, 0.0F, 1.0F, -0.3142F, 0.0F, -0.2094F));

		PartDefinition horn_top_right = head.addOrReplaceChild("horn_top_right", CubeListBuilder.create(), PartPose.offset(5.0F, -9.0F, -3.0F));

		PartDefinition horn_top_right_3_r1 = horn_top_right.addOrReplaceChild("horn_top_right_3_r1", CubeListBuilder.create().texOffs(112, 0).mirror().addBox(-1.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(1.0F, -10.0F, 2.0F, -0.6632F, 0.0F, -0.1745F));

		PartDefinition horn_top_right_2_r1 = horn_top_right.addOrReplaceChild("horn_top_right_2_r1", CubeListBuilder.create().texOffs(96, 9).mirror().addBox(-2.0F, -6.0F, -2.0F, 4.0F, 6.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(1.0F, -5.0F, 0.0F, -0.4887F, 0.0F, 0.1047F));

		PartDefinition horn_top_right_1_r1 = horn_top_right.addOrReplaceChild("horn_top_right_1_r1", CubeListBuilder.create().texOffs(96, 0).mirror().addBox(-4.0F, -5.0F, -4.0F, 4.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(2.0F, 0.0F, 1.0F, -0.3142F, 0.0F, 0.2094F));

		PartDefinition horn_mid_left = head.addOrReplaceChild("horn_mid_left", CubeListBuilder.create(), PartPose.offset(-8.0F, -6.0F, -3.0F));

		PartDefinition horn_mid_left_3_r1 = horn_mid_left.addOrReplaceChild("horn_mid_left_3_r1", CubeListBuilder.create().texOffs(112, 0).addBox(-2.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.0F, -7.0F, 2.0F, -0.6283F, 0.0F, -0.0698F));

		PartDefinition horn_mid_left_2_r1 = horn_mid_left.addOrReplaceChild("horn_mid_left_2_r1", CubeListBuilder.create().texOffs(96, 9).addBox(-3.0F, -6.0F, -2.0F, 4.0F, 6.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0F, -2.0F, 0.0F, -0.4538F, 0.0F, -0.2793F));

		PartDefinition horn_mid_left_1_r1 = horn_mid_left.addOrReplaceChild("horn_mid_left_1_r1", CubeListBuilder.create().texOffs(96, 19).addBox(0.0F, -4.0F, -4.0F, 5.0F, 4.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0F, 0.0F, 1.0F, -0.2793F, 0.0F, -0.384F));

		PartDefinition horn_mid_right = head.addOrReplaceChild("horn_mid_right", CubeListBuilder.create(), PartPose.offset(8.0F, -6.0F, -3.0F));

		PartDefinition horn_mid_right_3_r1 = horn_mid_right.addOrReplaceChild("horn_mid_right_3_r1", CubeListBuilder.create().texOffs(112, 0).mirror().addBox(-1.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(7.0F, -7.0F, 2.0F, -0.6283F, 0.0F, 0.0698F));

		PartDefinition horn_mid_right_2_r1 = horn_mid_right.addOrReplaceChild("horn_mid_right_2_r1", CubeListBuilder.create().texOffs(96, 9).mirror().addBox(-1.0F, -6.0F, -2.0F, 4.0F, 6.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(5.0F, -2.0F, 0.0F, -0.4538F, 0.0F, 0.2793F));

		PartDefinition horn_mid_right_1_r1 = horn_mid_right.addOrReplaceChild("horn_mid_right_1_r1", CubeListBuilder.create().texOffs(96, 19).mirror().addBox(-5.0F, -4.0F, -4.0F, 5.0F, 4.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(5.0F, 0.0F, 1.0F, -0.2793F, 0.0F, 0.384F));

		PartDefinition horn_bottom_left = head.addOrReplaceChild("horn_bottom_left", CubeListBuilder.create(), PartPose.offset(-8.0F, -1.0F, -2.0F));

		PartDefinition horn_bottom_left_2_r1 = horn_bottom_left.addOrReplaceChild("horn_bottom_left_2_r1", CubeListBuilder.create().texOffs(112, 9).addBox(-3.0F, -5.0F, -2.0F, 3.0F, 5.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-7.0F, 0.0F, -1.0F, -0.2443F, 0.1396F, -0.1047F));

		PartDefinition horn_bottom_left_1_r1 = horn_bottom_left.addOrReplaceChild("horn_bottom_left_1_r1", CubeListBuilder.create().texOffs(96, 27).addBox(-4.0F, -3.0F, -3.0F, 4.0F, 3.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-3.0F, 2.0F, -1.0F, -0.1396F, 0.1745F, -0.2793F));

		PartDefinition horn_bottom_right = head.addOrReplaceChild("horn_bottom_right", CubeListBuilder.create(), PartPose.offset(8.0F, -1.0F, -2.0F));

		PartDefinition horn_bottom_right_2_r1 = horn_bottom_right.addOrReplaceChild("horn_bottom_right_2_r1", CubeListBuilder.create().texOffs(112, 9).mirror().addBox(0.0F, -5.0F, -2.0F, 3.0F, 5.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(7.0F, 0.0F, -1.0F, -0.2443F, -0.1396F, 0.1047F));

		PartDefinition horn_bottom_right_1_r1 = horn_bottom_right.addOrReplaceChild("horn_bottom_right_1_r1", CubeListBuilder.create().texOffs(96, 27).mirror().addBox(0.0F, -3.0F, -3.0F, 4.0F, 3.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(3.0F, 2.0F, -1.0F, -0.1396F, -0.1745F, 0.2793F));

		PartDefinition spine_crystals = body.addOrReplaceChild("spine_crystals", CubeListBuilder.create(), PartPose.offset(0.0F, -16.0F, 4.0F));

		PartDefinition crystal_flank_mid_right_r1 = spine_crystals.addOrReplaceChild("crystal_flank_mid_right_r1", CubeListBuilder.create().texOffs(218, 85).mirror().addBox(-4.0F, -8.0F, 0.0F, 4.0F, 8.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(10.0F, 0.0F, 4.0F, -0.6981F, 0.0F, 0.3142F));

		PartDefinition crystal_flank_mid_left_r1 = spine_crystals.addOrReplaceChild("crystal_flank_mid_left_r1", CubeListBuilder.create().texOffs(218, 85).addBox(0.0F, -8.0F, 0.0F, 4.0F, 8.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-10.0F, 0.0F, 4.0F, -0.6981F, 0.0F, -0.3142F));

		PartDefinition crystal_flank_upper_right_r1 = spine_crystals.addOrReplaceChild("crystal_flank_upper_right_r1", CubeListBuilder.create().texOffs(198, 101).mirror().addBox(-4.0F, -10.0F, -4.0F, 4.0F, 10.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(15.0F, -12.0F, -7.0F, -0.384F, 0.0F, 0.3491F));

		PartDefinition crystal_flank_upper_left_r1 = spine_crystals.addOrReplaceChild("crystal_flank_upper_left_r1", CubeListBuilder.create().texOffs(198, 101).addBox(0.0F, -10.0F, -4.0F, 4.0F, 10.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-15.0F, -12.0F, -7.0F, -0.384F, 0.0F, -0.3491F));

		PartDefinition crystal_spine_6_r1 = spine_crystals.addOrReplaceChild("crystal_spine_6_r1", CubeListBuilder.create().texOffs(218, 85).addBox(-2.0F, -6.0F, -2.0F, 4.0F, 6.0F, 2.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 15.0F, 10.0F, -0.384F, 0.0F, 0.0F));

		PartDefinition crystal_spine_5_r1 = spine_crystals.addOrReplaceChild("crystal_spine_5_r1", CubeListBuilder.create().texOffs(218, 85).addBox(-2.0F, -8.0F, 0.0F, 4.0F, 8.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 10.0F, 8.0F, -0.8727F, 0.0F, 0.0F));

		PartDefinition crystal_spine_4_r1 = spine_crystals.addOrReplaceChild("crystal_spine_4_r1", CubeListBuilder.create().texOffs(176, 101).addBox(-3.0F, -10.0F, 0.0F, 6.0F, 10.0F, 5.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, 2.0F, 4.0F, -0.7854F, 0.0F, 0.0F));

		PartDefinition crystal_spine_3_r1 = spine_crystals.addOrReplaceChild("crystal_spine_3_r1", CubeListBuilder.create().texOffs(206, 64).addBox(-3.0F, -12.0F, -6.0F, 6.0F, 12.0F, 6.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -3.0F, 4.0F, -0.6283F, 0.0F, 0.0F));

		PartDefinition crystal_spine_2_r1 = spine_crystals.addOrReplaceChild("crystal_spine_2_r1", CubeListBuilder.create().texOffs(176, 64).addBox(-4.0F, -14.0F, -5.0F, 8.0F, 14.0F, 5.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -14.0F, -2.0F, -0.5236F, 0.0F, 0.0F));

		PartDefinition crystal_spine_1_r1 = spine_crystals.addOrReplaceChild("crystal_spine_1_r1", CubeListBuilder.create().texOffs(176, 85).addBox(-3.0F, -10.0F, -6.0F, 6.0F, 10.0F, 6.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(0.0F, -14.0F, -5.0F, -0.3142F, 0.0F, 0.0F));

		PartDefinition leg_front_left = body.addOrReplaceChild("leg_front_left", CubeListBuilder.create().texOffs(96, 64).addBox(-10.0F, -7.0F, -7.0F, 11.0F, 11.0F, 13.0F, new CubeDeformation(0.0F))
		.texOffs(96, 88).addBox(-10.0F, 4.0F, -5.0F, 9.0F, 14.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-16.0F, -20.0F, -11.0F, -0.2443F, 0.0F, 0.0F));

		PartDefinition pauldron_spike_b_left_r1 = leg_front_left.addOrReplaceChild("pauldron_spike_b_left_r1", CubeListBuilder.create().texOffs(162, 118).addBox(-2.0F, -5.0F, -2.0F, 3.0F, 5.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-10.0F, -3.0F, 2.0F, 0.0F, 0.0F, -0.5934F));

		PartDefinition pauldron_spike_a_left_r1 = leg_front_left.addOrReplaceChild("pauldron_spike_a_left_r1", CubeListBuilder.create().texOffs(150, 118).addBox(-2.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-6.0F, -7.0F, -1.0F, 0.0F, 0.0F, -0.3142F));

		PartDefinition forearm_front_left = leg_front_left.addOrReplaceChild("forearm_front_left", CubeListBuilder.create().texOffs(96, 111).addBox(-5.0F, 0.0F, -7.0F, 10.0F, 16.0F, 11.0F, new CubeDeformation(0.0F)), PartPose.offset(-6.0F, 18.0F, -1.0F));

		PartDefinition forearm_spike_b_left_r1 = forearm_front_left.addOrReplaceChild("forearm_spike_b_left_r1", CubeListBuilder.create().texOffs(150, 118).addBox(-3.0F, -5.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0F, 13.0F, 0.0F, -0.2793F, 0.0F, -0.4887F));

		PartDefinition forearm_spike_a_left_r1 = forearm_front_left.addOrReplaceChild("forearm_spike_a_left_r1", CubeListBuilder.create().texOffs(138, 118).addBox(-3.0F, -6.0F, -2.0F, 3.0F, 7.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-5.0F, 7.0F, 1.0F, -0.2793F, 0.0F, -0.4189F));

		PartDefinition claw_front_left = forearm_front_left.addOrReplaceChild("claw_front_left", CubeListBuilder.create().texOffs(136, 88).addBox(-5.0F, 0.0F, -6.0F, 10.0F, 6.0F, 10.0F, new CubeDeformation(0.0F))
		.texOffs(144, 74).addBox(-5.0F, 6.0F, -7.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(144, 74).addBox(-1.0F, 6.0F, -7.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(158, 74).addBox(3.0F, 6.0F, -6.0F, 2.0F, 5.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(144, 74).addBox(4.0F, 4.0F, -2.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 16.0F, -2.0F));

		PartDefinition leg_front_right = body.addOrReplaceChild("leg_front_right", CubeListBuilder.create().texOffs(96, 64).mirror().addBox(-1.0F, -7.0F, -7.0F, 11.0F, 11.0F, 13.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(96, 88).mirror().addBox(1.0F, 4.0F, -5.0F, 9.0F, 14.0F, 9.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(16.0F, -20.0F, -11.0F, -0.2443F, 0.0F, 0.0F));

		PartDefinition pauldron_spike_b_right_r1 = leg_front_right.addOrReplaceChild("pauldron_spike_b_right_r1", CubeListBuilder.create().texOffs(162, 118).mirror().addBox(-1.0F, -5.0F, -2.0F, 3.0F, 5.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(10.0F, -3.0F, 2.0F, 0.0F, 0.0F, 0.5934F));

		PartDefinition pauldron_spike_a_right_r1 = leg_front_right.addOrReplaceChild("pauldron_spike_a_right_r1", CubeListBuilder.create().texOffs(150, 118).mirror().addBox(-1.0F, -6.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(6.0F, -7.0F, -1.0F, 0.0F, 0.0F, 0.3142F));

		PartDefinition forearm_front_right = leg_front_right.addOrReplaceChild("forearm_front_right", CubeListBuilder.create().texOffs(96, 111).mirror().addBox(-5.0F, 0.0F, -7.0F, 10.0F, 16.0F, 11.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(6.0F, 18.0F, -1.0F));

		PartDefinition forearm_spike_b_right_r1 = forearm_front_right.addOrReplaceChild("forearm_spike_b_right_r1", CubeListBuilder.create().texOffs(150, 118).mirror().addBox(0.0F, -5.0F, -2.0F, 3.0F, 6.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(5.0F, 13.0F, 0.0F, -0.2793F, 0.0F, 0.4887F));

		PartDefinition forearm_spike_a_right_r1 = forearm_front_right.addOrReplaceChild("forearm_spike_a_right_r1", CubeListBuilder.create().texOffs(138, 118).mirror().addBox(0.0F, -6.0F, -2.0F, 3.0F, 7.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(5.0F, 7.0F, 1.0F, -0.2793F, 0.0F, 0.4189F));

		PartDefinition claw_front_right = forearm_front_right.addOrReplaceChild("claw_front_right", CubeListBuilder.create().texOffs(136, 88).mirror().addBox(-5.0F, 0.0F, -6.0F, 10.0F, 6.0F, 10.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(144, 74).mirror().addBox(2.0F, 6.0F, -7.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(144, 74).mirror().addBox(-2.0F, 6.0F, -7.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(158, 74).mirror().addBox(-5.0F, 6.0F, -6.0F, 2.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(144, 74).mirror().addBox(-7.0F, 4.0F, -2.0F, 3.0F, 5.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, 16.0F, -2.0F));

		PartDefinition leg_back_left = body.addOrReplaceChild("leg_back_left", CubeListBuilder.create().texOffs(144, 144).addBox(-9.0F, -2.0F, -8.0F, 9.0F, 12.0F, 14.0F, new CubeDeformation(0.0F))
		.texOffs(144, 64).addBox(-8.0F, 2.0F, -11.0F, 7.0F, 7.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offset(-11.0F, 4.0F, 4.0F));

		PartDefinition shin_back_left = leg_back_left.addOrReplaceChild("shin_back_left", CubeListBuilder.create().texOffs(144, 170).addBox(-4.0F, 0.0F, -5.0F, 8.0F, 9.0F, 10.0F, new CubeDeformation(0.0F)), PartPose.offset(-4.0F, 10.0F, 1.0F));

		PartDefinition claw_back_left = shin_back_left.addOrReplaceChild("claw_back_left", CubeListBuilder.create().texOffs(144, 189).addBox(-5.0F, 0.0F, -10.0F, 10.0F, 5.0F, 15.0F, new CubeDeformation(0.0F))
		.texOffs(138, 111).addBox(-5.0F, 2.0F, -14.0F, 3.0F, 3.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(138, 111).addBox(-1.0F, 2.0F, -14.0F, 3.0F, 3.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(152, 111).addBox(3.0F, 2.0F, -14.0F, 2.0F, 3.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 9.0F, 0.0F));

		PartDefinition leg_back_right = body.addOrReplaceChild("leg_back_right", CubeListBuilder.create().texOffs(144, 144).mirror().addBox(0.0F, -2.0F, -8.0F, 9.0F, 12.0F, 14.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(144, 64).mirror().addBox(1.0F, 2.0F, -11.0F, 7.0F, 7.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(11.0F, 4.0F, 4.0F));

		PartDefinition shin_back_right = leg_back_right.addOrReplaceChild("shin_back_right", CubeListBuilder.create().texOffs(144, 170).mirror().addBox(-4.0F, 0.0F, -5.0F, 8.0F, 9.0F, 10.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(4.0F, 10.0F, 1.0F));

		PartDefinition claw_back_right = shin_back_right.addOrReplaceChild("claw_back_right", CubeListBuilder.create().texOffs(144, 189).mirror().addBox(-5.0F, 0.0F, -10.0F, 10.0F, 5.0F, 15.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(138, 111).mirror().addBox(2.0F, 2.0F, -14.0F, 3.0F, 3.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(138, 111).mirror().addBox(-2.0F, 2.0F, -14.0F, 3.0F, 3.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(152, 111).mirror().addBox(-5.0F, 2.0F, -14.0F, 2.0F, 3.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, 9.0F, 0.0F));

		PartDefinition tail_base = body.addOrReplaceChild("tail_base", CubeListBuilder.create().texOffs(0, 160).addBox(-7.0F, -5.0F, 0.0F, 14.0F, 10.0F, 11.0F, new CubeDeformation(0.0F))
		.texOffs(92, 182).addBox(-2.0F, -9.0F, 2.0F, 4.0F, 4.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(92, 182).addBox(-2.0F, -9.0F, 7.0F, 4.0F, 4.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 6.0F, 14.0F));

		PartDefinition tail_segment_1 = tail_base.addOrReplaceChild("tail_segment_1", CubeListBuilder.create().texOffs(52, 160).addBox(-6.0F, -4.0F, 0.0F, 12.0F, 9.0F, 11.0F, new CubeDeformation(0.0F))
		.texOffs(92, 182).addBox(-2.0F, -8.0F, 2.0F, 4.0F, 4.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(92, 182).addBox(-2.0F, -8.0F, 7.0F, 4.0F, 4.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 3.0F, 11.0F));

		PartDefinition tail_segment_2 = tail_segment_1.addOrReplaceChild("tail_segment_2", CubeListBuilder.create().texOffs(100, 160).addBox(-5.0F, -3.0F, 0.0F, 10.0F, 8.0F, 11.0F, new CubeDeformation(0.0F))
		.texOffs(106, 182).addBox(-1.0F, -7.0F, 2.0F, 2.0F, 4.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(106, 182).addBox(-1.0F, -7.0F, 7.0F, 2.0F, 4.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 3.0F, 11.0F));

		PartDefinition tail_segment_3 = tail_segment_2.addOrReplaceChild("tail_segment_3", CubeListBuilder.create().texOffs(0, 182).addBox(-4.0F, -3.0F, 0.0F, 8.0F, 7.0F, 11.0F, new CubeDeformation(0.0F))
		.texOffs(116, 182).addBox(-1.0F, -6.0F, 2.0F, 2.0F, 3.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(116, 182).addBox(-1.0F, -6.0F, 7.0F, 2.0F, 3.0F, 3.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 3.0F, 11.0F));

		PartDefinition tail_tip = tail_segment_3.addOrReplaceChild("tail_tip", CubeListBuilder.create().texOffs(40, 182).addBox(-3.0F, -2.0F, 0.0F, 6.0F, 5.0F, 9.0F, new CubeDeformation(0.0F))
		.texOffs(126, 182).addBox(-1.0F, -5.0F, 3.0F, 2.0F, 3.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(76, 182).addBox(-2.0F, -1.0F, 9.0F, 4.0F, 3.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 2.0F, 11.0F));

		return LayerDefinition.create(meshdefinition, 256, 256);
	}

	@Override
	public void setupAnim(AbyssalOverlordEntity entity, float limbSwing, float limbSwingAmount, float ageInTicks, float netHeadYaw, float headPitch) {

	}

	@Override
	public void renderToBuffer(PoseStack poseStack, VertexConsumer vertexConsumer, int packedLight, int packedOverlay, float red, float green, float blue, float alpha) {
		root.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
	}
}