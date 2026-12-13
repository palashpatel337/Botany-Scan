$(document).ready(function () {

	function readURL(input) {
		if (input.files && input.files[0]) {
			var reader = new FileReader();

			reader.onload = function (e) {
				$('#selected_image')
					.attr('src', e.target.result)
					.width(176)
					.height(176);
			}
			reader.readAsDataURL(input.files[0]);
		}
	}

	// Change event on file input
	$('#imagefile').change(function () {
		readURL(this);
	});

	// Clicking anywhere on the imgbox or middle overlay opens the file browser
	$('.imgbox, .middle, .add, #selected_image').on('click', function (e) {
		if (e.target.id !== 'imagefile') {
			$('#imagefile').trigger('click');
		}
	});

	// Drag & Drop support on imgbox
	var dropTarget = $('.imgbox');
	dropTarget.on('dragover dragenter', function (e) {
		e.preventDefault();
		e.stopPropagation();
		dropTarget.css('box-shadow', '0 0 10px #013220');
	});

	dropTarget.on('dragleave drop', function (e) {
		e.preventDefault();
		e.stopPropagation();
		dropTarget.css('box-shadow', 'none');
	});

	dropTarget.on('drop', function (e) {
		var dt = e.originalEvent.dataTransfer;
		if (dt && dt.files && dt.files.length) {
			$('#imagefile')[0].files = dt.files;
			readURL($('#imagefile')[0]);
		}
	});

	// Submit handler
	$("form#analysis-form").submit(function (event) {
		event.preventDefault();

		var analyze_button = $("button#analyze-button");
		var imagefile = $('#imagefile')[0].files;

		if (!imagefile || !imagefile.length) {
			alert("Please select a file to analyze!");
			return;
		}

		analyze_button.html("<span>Analyzing..</span>");
		analyze_button.prop("disabled", true);
		$("#result").html("<b>Analyzing...</b>");

		var fd = new FormData();
		fd.append('file', imagefile[0]);

		var loc = window.location;

		$.ajax({
			method: 'POST',
			async: true,
			url: loc.protocol + '//' + loc.hostname + ':' + loc.port + '/analyze',
			data: fd,
			processData: false,
			contentType: false,
		}).done(function (data) {
			console.log("Done Request!", data);
			$("#result").html("<b>Result= " + data.result + "</b>");
		}).fail(function (e) {
			console.log("Fail Request!", e);
			$("#result").html("<b style='color:red;'>Analysis failed. Please try again.</b>");
		}).always(function () {
			analyze_button.prop("disabled", false);
			analyze_button.html("<span>Analyze</span>");
			console.log("Submitted!");
		});
	});
});
